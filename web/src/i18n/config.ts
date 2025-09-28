export type Locale = "en" | "hi";

const dictionaries: Record<Locale, Record<string, string>> = {
	en: {
		appTitle: "AI Vision Chat",
		chatTitle: "Chat",
		inputPlaceholder: "Type a message",
		send: "Send",
		upload: "Upload",
		apiHealth: "API health",
		visionPrefix: "Vision",
	},
	hi: {
		appTitle: "एआई विज़न चैट",
		chatTitle: "चैट",
		inputPlaceholder: "संदेश लिखें",
		send: "भेजें",
		upload: "अपलोड",
		apiHealth: "एपीआई स्थिति",
		visionPrefix: "विज़न",
	},
};

let currentLocale: Locale = "en";

export function setLocale(locale: Locale) {
	currentLocale = locale in dictionaries ? locale : "en";
}

export function t(key: string): string {
	return dictionaries[currentLocale][key] ?? key;
}
