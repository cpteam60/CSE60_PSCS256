"use client";

import { useTheme } from "next-themes";

export function ThemeToggle() {
	const { theme, setTheme } = useTheme();
	const next = theme === "dark" ? "light" : "dark";
	return (
		<button
			aria-label="Toggle theme"
			onClick={() => setTheme(next)}
			className="rounded border px-3 py-1 text-sm"
		>
			{theme === "dark" ? "Light" : "Dark"}
		</button>
	);
}
