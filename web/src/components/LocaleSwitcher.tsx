"use client";

import { useState, useEffect } from "react";
import { setLocale, Locale } from "@/i18n/config";

export function LocaleSwitcher() {
	const [loc, setLoc] = useState<Locale>("en");
	useEffect(() => setLocale(loc), [loc]);
	return (
		<select
			value={loc}
			onChange={(e) => setLoc(e.target.value as Locale)}
			className="border rounded px-2 py-1 text-sm"
			aria-label="Select language"
		>
			<option value="en">English</option>
			<option value="hi">हिन्दी</option>
		</select>
	);
}
