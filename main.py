
import tkinter as tk
from tkinter import messagebox


class ListCaseTransformer:
    def __init__(self, root):
        self.root = root
        self.root.title("List Case Transformer")
        self.root.geometry("1000x680")
        self.root.minsize(800, 560)
        self.root.configure(bg="#f3f6fb")

        self.bg = "#f3f6fb"
        self.dark = "#172554"
        self.muted = "#64748b"

        tk.Label(
            root,
            text="List Case Transformer",
            font=("Segoe UI", 24, "bold"),
            fg=self.dark,
            bg=self.bg
        ).pack(pady=(22, 4))

        tk.Label(
            root,
            text="Convert every line to uppercase, lowercase, or title case",
            font=("Segoe UI", 11),
            fg=self.muted,
            bg=self.bg
        ).pack(pady=(0, 18))

        panels = tk.Frame(root, bg=self.bg)
        panels.pack(fill="both", expand=True, padx=24, pady=4)

        panels.columnconfigure(0, weight=1)
        panels.columnconfigure(1, weight=1)
        panels.rowconfigure(1, weight=1)

        tk.Label(
            panels, text="Input List",
            font=("Segoe UI", 12, "bold"),
            bg=self.bg, fg=self.dark
        ).grid(row=0, column=0, sticky="w", padx=(0, 12), pady=7)

        tk.Label(
            panels, text="Converted Output",
            font=("Segoe UI", 12, "bold"),
            bg=self.bg, fg=self.dark
        ).grid(row=0, column=1, sticky="w", padx=(12, 0), pady=7)

        self.input_text = tk.Text(
            panels, wrap="none",
            font=("Consolas", 12),
            bg="white", fg="#1e293b",
            relief="solid", bd=1,
            padx=12, pady=12, undo=True
        )
        self.input_text.grid(
            row=1, column=0, sticky="nsew", padx=(0, 12)
        )

        self.output_text = tk.Text(
            panels, wrap="none",
            font=("Consolas", 12),
            bg="#f8fafc", fg="#0f172a",
            relief="solid", bd=1,
            padx=12, pady=12
        )
        self.output_text.grid(
            row=1, column=1, sticky="nsew", padx=(12, 0)
        )
        self.output_text.config(state="disabled")

        controls = tk.Frame(root, bg=self.bg)
        controls.pack(pady=17)

        buttons = [
            ("UPPERCASE", self.to_upper, "#2563eb"),
            ("lowercase", self.to_lower, "#0f766e"),
            ("Title Case", self.to_title, "#7c3aed"),
            ("Sample Data", self.sample_data, "#475569"),
            ("Copy Output", self.copy_output, "#0891b2"),
            ("Clear", self.clear_all, "#dc2626")
        ]

        for label, command, color in buttons:
            tk.Button(
                controls,
                text=label,
                command=command,
                font=("Segoe UI", 10, "bold"),
                bg=color,
                fg="white",
                activebackground=color,
                activeforeground="white",
                relief="flat",
                bd=0,
                padx=13,
                pady=10,
                cursor="hand2"
            ).pack(side="left", padx=5)

        self.status = tk.Label(
            root,
            text="Ready | Enter text and choose a case conversion",
            font=("Segoe UI", 9),
            bg=self.bg,
            fg=self.muted,
            anchor="w"
        )
        self.status.pack(fill="x", padx=26, pady=(0, 14))

    def get_lines(self):
        return self.input_text.get("1.0", "end-1c").splitlines()

    def show_output(self, converted, mode):
        self.output_text.config(state="normal")
        self.output_text.delete("1.0", "end")
        self.output_text.insert("1.0", "\n".join(converted))
        self.output_text.config(state="disabled")

        count = sum(
            1 for line in self.get_lines() if line.strip()
        )
        self.status.config(
            text=f"Done | {mode} | {count} non-empty lines converted"
        )

    def convert(self, operation, mode):
        lines = self.get_lines()

        if not any(line.strip() for line in lines):
            messagebox.showwarning(
                "No input", "Please enter some text first."
            )
            self.status.config(text="Waiting for input")
            return

        converted = [
            operation(line) if line.strip() else line
            for line in lines
        ]

        self.show_output(converted, mode)

    def to_upper(self):
        self.convert(str.upper, "UPPERCASE")

    def to_lower(self):
        self.convert(str.lower, "lowercase")

    def to_title(self):
        self.convert(str.title, "Title Case")

    def sample_data(self):
        sample = (
            "sai sravani\n"
            "python programming\n"
            "DATA ANALYST\n"
            "hello world\n"
            "software engineer"
        )

        self.input_text.delete("1.0", "end")
        self.input_text.insert("1.0", sample)
        self.status.config(
            text="Sample data loaded | Choose a conversion"
        )

    def copy_output(self):
        result = self.output_text.get("1.0", "end-1c")

        if not result.strip():
            messagebox.showwarning(
                "No output", "Convert some text before copying."
            )
            return

        self.root.clipboard_clear()
        self.root.clipboard_append(result)
        self.root.update()

        messagebox.showinfo(
            "Copied", "Converted text copied to clipboard!"
        )
        self.status.config(text="Output copied to clipboard")

    def clear_all(self):
        self.input_text.delete("1.0", "end")

        self.output_text.config(state="normal")
        self.output_text.delete("1.0", "end")
        self.output_text.config(state="disabled")

        self.status.config(text="Ready | All text cleared")


if __name__ == "__main__":
    root = tk.Tk()
    app = ListCaseTransformer(root)
    root.mainloop()
