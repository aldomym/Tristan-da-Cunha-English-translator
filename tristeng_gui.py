#!/usr/bin/env python3
"""
Tristan da Cunha English (Tristanian) Translator - GUI Version
A desktop application for translating Standard American English to Tristanian.
"""

import tkinter as tk
from tkinter import ttk, scrolledtext, filedialog, messagebox
import sys
import os

# Add the current directory to path to import the translator
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from tristeng_translator import TristanianTranslator


class TristanianGUI:
    """Main GUI application for the Tristanian Translator."""

    def __init__(self, root):
        self.root = root
        self.translator = TristanianTranslator()
        self.setup_window()
        self.setup_styles()
        self.create_widgets()

    def setup_window(self):
        """Configure the main window."""
        self.root.title("Tristanian Translator — Tristan da Cunha English")
        self.root.geometry("900x650")
        self.root.minsize(700, 500)

        # Center window on screen
        self.root.update_idletasks()
        x = (self.root.winfo_screenwidth() // 2) - (900 // 2)
        y = (self.root.winfo_screenheight() // 2) - (650 // 2)
        self.root.geometry(f"900x650+{x}+{y}")

        # Try to set icon (will fail gracefully if not available)
        try:
            # Create a simple icon programmatically
            pass
        except:
            pass

    def setup_styles(self):
        """Configure custom styles."""
        style = ttk.Style()

        # Configure colors for a clean, modern look
        self.colors = {
            'bg': '#f5f5f0',
            'fg': '#2d2d2d',
            'accent': '#2c5f7c',
            'accent_light': '#3a7ba5',
            'secondary': '#8b7355',
            'input_bg': '#ffffff',
            'output_bg': '#fafafa',
            'border': '#d0c8b8',
            'button_bg': '#2c5f7c',
            'button_fg': '#ffffff',
            'button_hover': '#3a7ba5',
        }

        self.root.configure(bg=self.colors['bg'])

        style.configure('TFrame', background=self.colors['bg'])
        style.configure('TLabel', background=self.colors['bg'], foreground=self.colors['fg'], font=('Segoe UI', 10))
        style.configure('Header.TLabel', font=('Segoe UI', 14, 'bold'), foreground=self.colors['accent'])
        style.configure('SubHeader.TLabel', font=('Segoe UI', 10), foreground=self.colors['secondary'])
        style.configure('TButton', font=('Segoe UI', 10), padding=(15, 8))
        style.configure('Accent.TButton', font=('Segoe UI', 10, 'bold'), padding=(20, 10))
        style.configure('TCheckbutton', background=self.colors['bg'], font=('Segoe UI', 9))
        style.configure('TLabelframe', background=self.colors['bg'], borderwidth=1, relief='solid')
        style.configure('TLabelframe.Label', background=self.colors['bg'], foreground=self.colors['accent'], font=('Segoe UI', 10, 'bold'))

    def create_widgets(self):
        """Create all GUI widgets."""
        # Main container
        main_frame = ttk.Frame(self.root, padding=20)
        main_frame.pack(fill=tk.BOTH, expand=True)

        # Header
        self.create_header(main_frame)

        # Input section
        self.create_input_section(main_frame)

        # Options
        self.create_options_section(main_frame)

        # Action buttons
        self.create_action_buttons(main_frame)

        # Output section
        self.create_output_section(main_frame)

        # Status bar
        self.create_status_bar(main_frame)

        # Bind keyboard shortcuts
        self.bind_shortcuts()

    def create_header(self, parent):
        """Create the header area."""
        header_frame = ttk.Frame(parent)
        header_frame.pack(fill=tk.X, pady=(0, 20))

        # Title
        title_label = ttk.Label(header_frame, text="Tristanian Translator", style='Header.TLabel')
        title_label.pack(anchor=tk.W)

        # Subtitle
        subtitle = ttk.Label(
            header_frame,
            text="Translate Standard American English → Tristan da Cunha English (Tristanian)",
            style='SubHeader.TLabel'
        )
        subtitle.pack(anchor=tk.W, pady=(2, 0))

        # Separator
        sep = ttk.Separator(header_frame, orient='horizontal')
        sep.pack(fill=tk.X, pady=(10, 0))

    def create_input_section(self, parent):
        """Create the input text area."""
        input_frame = ttk.LabelFrame(parent, text="Input (Standard American English)", padding=10)
        input_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 10))

        # Toolbar for input
        input_toolbar = ttk.Frame(input_frame)
        input_toolbar.pack(fill=tk.X, pady=(0, 5))

        ttk.Button(input_toolbar, text="📁 Load File", command=self.load_input_file).pack(side=tk.LEFT, padx=(0, 5))
        ttk.Button(input_toolbar, text="🗑 Clear", command=self.clear_input).pack(side=tk.LEFT, padx=5)

        # Character count
        self.input_char_count = ttk.Label(input_toolbar, text="0 characters", font=('Segoe UI', 8), foreground=self.colors['secondary'])
        self.input_char_count.pack(side=tk.RIGHT)

        # Text area
        self.input_text = scrolledtext.ScrolledText(
            input_frame,
            wrap=tk.WORD,
            font=('Segoe UI', 11),
            bg=self.colors['input_bg'],
            fg=self.colors['fg'],
            insertbackground=self.colors['fg'],
            selectbackground=self.colors['accent'],
            selectforeground='white',
            borderwidth=1,
            relief='solid',
            height=10
        )
        self.input_text.pack(fill=tk.BOTH, expand=True)
        self.input_text.bind('<KeyRelease>', self.update_input_count)

        # Placeholder text
        self.input_placeholder = "Type or paste English text here...\n\nExample: \"She sings real good. Where are you going? Five pounds for two men.\""
        self.show_placeholder()
        self.input_text.bind('<FocusIn>', self.hide_placeholder)
        self.input_text.bind('<FocusOut>', self.show_placeholder)

    def create_options_section(self, parent):
        """Create translation options."""
        options_frame = ttk.LabelFrame(parent, text="Translation Options", padding=10)
        options_frame.pack(fill=tk.X, pady=(0, 10))

        # Phonology checkbox
        self.apply_phonology = tk.BooleanVar(value=True)
        phonology_cb = ttk.Checkbutton(
            options_frame,
            text="Apply phonological spelling (h-insertion, glottal stops, devoicing, monophthongization)",
            variable=self.apply_phonology
        )
        phonology_cb.pack(anchor=tk.W, pady=2)

        # Additional options row
        options_row = ttk.Frame(options_frame)
        options_row.pack(fill=tk.X, pady=(5, 0))

        # Generate toponym button
        ttk.Button(options_row, text="🏝 Generate Tristanian Place Name", command=self.generate_toponym).pack(side=tk.LEFT)

        # Swap button
        ttk.Button(options_row, text="⇄ Swap", command=self.swap_text).pack(side=tk.RIGHT, padx=(5, 0))

    def create_action_buttons(self, parent):
        """Create main action buttons."""
        button_frame = ttk.Frame(parent)
        button_frame.pack(fill=tk.X, pady=(0, 10))

        # Translate button (primary)
        self.translate_btn = ttk.Button(
            button_frame,
            text="🌊 Translate to Tristanian",
            command=self.translate,
            style='Accent.TButton'
        )
        self.translate_btn.pack(side=tk.LEFT, ipadx=10, ipady=5)

        # Secondary buttons
        ttk.Button(button_frame, text="📋 Copy Result", command=self.copy_output).pack(side=tk.RIGHT, padx=5)
        ttk.Button(button_frame, text="💾 Save Result", command=self.save_output).pack(side=tk.RIGHT, padx=5)

    def create_output_section(self, parent):
        """Create the output text area."""
        output_frame = ttk.LabelFrame(parent, text="Output (Tristanian)", padding=10)
        output_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 10))

        # Toolbar for output
        output_toolbar = ttk.Frame(output_frame)
        output_toolbar.pack(fill=tk.X, pady=(0, 5))

        self.output_char_count = ttk.Label(output_toolbar, text="0 characters", font=('Segoe UI', 8), foreground=self.colors['secondary'])
        self.output_char_count.pack(side=tk.RIGHT)

        # Text area (read-only)
        self.output_text = scrolledtext.ScrolledText(
            output_frame,
            wrap=tk.WORD,
            font=('Consolas', 11),
            bg=self.colors['output_bg'],
            fg=self.colors['fg'],
            insertbackground=self.colors['fg'],
            selectbackground=self.colors['accent'],
            selectforeground='white',
            borderwidth=1,
            relief='solid',
            height=10,
            state=tk.DISABLED
        )
        self.output_text.pack(fill=tk.BOTH, expand=True)

    def create_status_bar(self, parent):
        """Create status bar at bottom."""
        self.status_var = tk.StringVar(value="Ready")
        status_bar = ttk.Label(parent, textvariable=self.status_var, font=('Segoe UI', 9), foreground=self.colors['secondary'], anchor=tk.W)
        status_bar.pack(fill=tk.X, side=tk.BOTTOM)

    def bind_shortcuts(self):
        """Bind keyboard shortcuts."""
        self.root.bind('<Control-Return>', lambda e: self.translate())
        self.root.bind('<Control-s>', lambda e: self.save_output())
        self.root.bind('<Control-c>', lambda e: self.copy_output())
        self.root.bind('<Control-o>', lambda e: self.load_input_file())
        self.root.bind('<F5>', lambda e: self.generate_toponym())

    def show_placeholder(self, event=None):
        """Show placeholder text when input is empty and not focused."""
        if not self.input_text.get('1.0', 'end-1c').strip():
            self.input_text.delete('1.0', tk.END)
            self.input_text.insert('1.0', self.input_placeholder)
            self.input_text.configure(fg=self.colors['secondary'])

    def hide_placeholder(self, event=None):
        """Hide placeholder text on focus."""
        if self.input_text.get('1.0', 'end-1c') == self.input_placeholder:
            self.input_text.delete('1.0', tk.END)
            self.input_text.configure(fg=self.colors['fg'])

    def update_input_count(self, event=None):
        """Update character count for input."""
        text = self.input_text.get('1.0', 'end-1c')
        if text == self.input_placeholder:
            count = 0
        else:
            count = len(text)
        self.input_char_count.config(text=f"{count:,} characters")

    def update_output_count(self):
        """Update character count for output."""
        text = self.output_text.get('1.0', 'end-1c')
        count = len(text)
        self.output_char_count.config(text=f"{count:,} characters")

    def clear_input(self):
        """Clear the input text area."""
        self.input_text.delete('1.0', tk.END)
        self.show_placeholder()
        self.update_input_count()
        self.status_var.set("Input cleared")

    def load_input_file(self):
        """Load text from a file."""
        filepath = filedialog.askopenfilename(
            title="Load Text File",
            filetypes=[("Text files", "*.txt"), ("All files", "*.*")]
        )
        if filepath:
            try:
                with open(filepath, 'r', encoding='utf-8') as f:
                    content = f.read()
                self.input_text.delete('1.0', tk.END)
                self.input_text.insert('1.0', content)
                self.input_text.configure(fg=self.colors['fg'])
                self.update_input_count()
                self.status_var.set(f"Loaded: {os.path.basename(filepath)}")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to load file:\n{e}")

    def save_output(self):
        """Save output to a file."""
        content = self.output_text.get('1.0', 'end-1c')
        if not content.strip():
            messagebox.showwarning("Warning", "No output to save")
            return

        filepath = filedialog.asksaveasfilename(
            title="Save Translation",
            defaultextension=".txt",
            filetypes=[("Text files", "*.txt"), ("All files", "*.*")]
        )
        if filepath:
            try:
                with open(filepath, 'w', encoding='utf-8') as f:
                    f.write(content)
                self.status_var.set(f"Saved: {os.path.basename(filepath)}")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to save file:\n{e}")

    def copy_output(self):
        """Copy output to clipboard."""
        content = self.output_text.get('1.0', 'end-1c')
        if content.strip():
            self.root.clipboard_clear()
            self.root.clipboard_append(content)
            self.status_var.set("Copied to clipboard")
        else:
            messagebox.showwarning("Warning", "No output to copy")

    def swap_text(self):
        """Swap input and output text."""
        input_content = self.input_text.get('1.0', 'end-1c')
        output_content = self.output_text.get('1.0', 'end-1c')

        if input_content == self.input_placeholder:
            input_content = ""

        # Set output to input
        self.output_text.config(state=tk.NORMAL)
        self.output_text.delete('1.0', tk.END)
        self.output_text.insert('1.0', input_content)
        self.output_text.config(state=tk.DISABLED)

        # Set input to output
        self.input_text.delete('1.0', tk.END)
        if output_content.strip():
            self.input_text.insert('1.0', output_content)
            self.input_text.configure(fg=self.colors['fg'])
        else:
            self.show_placeholder()

        self.update_input_count()
        self.update_output_count()
        self.status_var.set("Swapped input and output")

    def translate(self):
        """Perform translation."""
        input_content = self.input_text.get('1.0', 'end-1c')

        if input_content == self.input_placeholder or not input_content.strip():
            messagebox.showwarning("Warning", "Please enter some text to translate")
            return

        self.translate_btn.config(state=tk.DISABLED, text="Translating...")
        self.status_var.set("Translating...")
        self.root.update()

        try:
            result = self.translator.translate(input_content, apply_phonology=self.apply_phonology.get())

            self.output_text.config(state=tk.NORMAL)
            self.output_text.delete('1.0', tk.END)
            self.output_text.insert('1.0', result)
            self.output_text.config(state=tk.DISABLED)

            self.update_output_count()
            self.status_var.set("Translation complete")
        except Exception as e:
            messagebox.showerror("Error", f"Translation failed:\n{e}")
            self.status_var.set("Translation failed")
        finally:
            self.translate_btn.config(state=tk.NORMAL, text="🌊 Translate to Tristanian")

    def generate_toponym(self):
        """Generate a Tristanian place name."""
        toponym = self.translator.generate_toponym()

        # Show in a nice dialog
        dialog = tk.Toplevel(self.root)
        dialog.title("Tristanian Place Name")
        dialog.geometry("400x200")
        dialog.resizable(False, False)
        dialog.transient(self.root)
        dialog.grab_set()

        # Center on parent
        dialog.update_idletasks()
        x = self.root.winfo_x() + (self.root.winfo_width() // 2) - 200
        y = self.root.winfo_y() + (self.root.winfo_height() // 2) - 100
        dialog.geometry(f"400x200+{x}+{y}")

        dialog.configure(bg=self.colors['bg'])

        ttk.Label(dialog, text="Generated Tristanian Toponym", style='Header.TLabel').pack(pady=(20, 10))

        name_frame = ttk.Frame(dialog)
        name_frame.pack(pady=10)

        name_label = ttk.Label(name_frame, text=toponym, font=('Consolas', 16, 'bold'), foreground=self.colors['accent'])
        name_label.pack()

        ttk.Label(dialog, text="Descriptive place name in the Tristanian tradition", style='SubHeader.TLabel').pack(pady=(5, 15))

        btn_frame = ttk.Frame(dialog)
        btn_frame.pack(pady=10)

        def copy_and_close():
            self.root.clipboard_clear()
            self.root.clipboard_append(toponym)
            dialog.destroy()
            self.status_var.set(f"Copied toponym: {toponym}")

        def generate_another():
            new_toponym = self.translator.generate_toponym()
            name_label.config(text=new_toponym)
            nonlocal toponym
            toponym = new_toponym

        ttk.Button(btn_frame, text="Copy", command=copy_and_close).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="Another", command=generate_another).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="Close", command=dialog.destroy).pack(side=tk.LEFT, padx=5)


def main():
    """Main entry point for the GUI application."""
    root = tk.Tk()

    # Set DPI awareness on Windows for sharp rendering
    try:
        from ctypes import windll
        windll.shcore.SetProcessDpiAwareness(1)
    except:
        pass

    app = TristanianGUI(root)
    root.mainloop()


if __name__ == '__main__':
    main()