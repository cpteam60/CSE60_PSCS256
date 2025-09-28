from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from typing import List, Optional
from sqlalchemy.orm import Session
from core.db import get_db
from models.user import User
from models.conversation import Conversation, Message
from services.nlp_service import NLPService
from services.vision_service import VisionService

router = APIRouter()
nlp_service = NLPService()
vision_service = VisionService()

class ChatMessage(BaseModel):
	role: str
	content: str

class ChatRequest(BaseModel):
	# make fields permissive to avoid 422 caused by minor client differences
	messages: List[ChatMessage]
	conversation_id: Optional[int] = None
	conversationId: Optional[int] = None
	user_id: Optional[int] = None
	image_analysis: Optional[dict] = None
	imageAnalysis: Optional[dict] = None

@router.post('/complete')
async def complete(req: ChatRequest, db: Session = Depends(get_db)):
	"""Complete chat with AI response"""
	try:
		# Validate messages
		if not req.messages:
			raise HTTPException(status_code=400, detail="Messages list cannot be empty")
		
		# Convert Pydantic models to dict format for NLP service
		messages = [{"role": msg.role, "content": msg.content} for msg in req.messages]
		
		# Normalize incoming aliases
		conversation_id = req.conversation_id or req.conversationId
		image_analysis = req.image_analysis or req.imageAnalysis

		# Generate AI response
		reply = nlp_service.complete(messages, image_analysis)
		
		# Save user message and AI response to database if conversation_id provided
		if conversation_id:
			# Verify conversation exists
			conversation = db.query(Conversation).filter(Conversation.id == req.conversation_id).first()
			if not conversation:
				raise HTTPException(status_code=404, detail="Conversation not found")
			
			# Save user message
			user_msg = Message(
				conversation_id=conversation_id,
				role="user",
				content=req.messages[-1].content
			)
			db.add(user_msg)
			
			# Save AI response
			ai_msg = Message(
				conversation_id=conversation_id,
				role="assistant",
				content=reply
			)
			db.add(ai_msg)
			db.commit()
		
		return {'reply': reply}
		
	except HTTPException:
		raise
	except Exception as e:
		raise HTTPException(status_code=500, detail=f"Chat completion failed: {str(e)}")

class ConversationCreate(BaseModel):
	title: Optional[str] = None
	user_id: Optional[int] = None

class ConversationOut(BaseModel):
	id: int
	title: Optional[str]
	class Config:
		from_attributes = True

@router.post('/conversations', response_model=ConversationOut)
async def create_conversation(body: ConversationCreate, db: Session = Depends(get_db)):
	conv = Conversation(title=body.title, user_id=body.user_id)
	db.add(conv)
	db.commit()
	db.refresh(conv)
	return conv

@router.get('/conversations', response_model=List[ConversationOut])
async def list_conversations(user_id: Optional[int] = None, db: Session = Depends(get_db)):
	q = db.query(Conversation)
	if user_id is not None:
		q = q.filter(Conversation.user_id == user_id)
	return q.order_by(Conversation.created_at.desc()).all()

class MessageCreate(BaseModel):
	role: str
	content: str

class MessageOut(BaseModel):
	id: int
	role: str
	content: str
	class Config:
		from_attributes = True

@router.post('/conversations/{conversation_id}/messages', response_model=MessageOut)
async def add_message(conversation_id: int, body: MessageCreate, db: Session = Depends(get_db)):
	conv = db.query(Conversation).get(conversation_id)
	if not conv:
		raise HTTPException(status_code=404, detail='Conversation not found')
	msg = Message(conversation_id=conversation_id, role=body.role, content=body.content)
	db.add(msg)
	db.commit()
	db.refresh(msg)
	return msg

@router.get('/conversations/{conversation_id}/messages', response_model=List[MessageOut])
async def get_messages(conversation_id: int, db: Session = Depends(get_db)):
	msgs = (
		db.query(Message)
		.filter(Message.conversation_id == conversation_id)
		.order_by(Message.created_at.asc())
		.all()
	)
	return msgs
