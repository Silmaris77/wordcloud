"""
Word Cloud Generator
A Python application for generating beautiful word clouds from text input.
"""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox, colorchooser
import tkinter.scrolledtext as scrolledtext
from PIL import Image, ImageTk
import os
from wordcloud_generator import WordCloudGenerator


class WordCloudApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Word Cloud Generator")
        self.root.geometry("1000x700")
        self.root.configure(bg='#f0f0f0')
        
        self.generator = WordCloudGenerator()
        self.current_wordcloud = None
        
        self.setup_ui()
        
    def setup_ui(self):
        # Main container
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configure grid weights
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=2)
        main_frame.rowconfigure(1, weight=1)
        
        # Left panel - Controls
        control_frame = ttk.LabelFrame(main_frame, text="Controls", padding="10")
        control_frame.grid(row=0, column=0, rowspan=2, sticky=(tk.W, tk.N, tk.S), padx=(0, 10))
        
        # Text input
        ttk.Label(control_frame, text="Text Input:").pack(anchor=tk.W, pady=(0, 5))
        
        self.text_input = scrolledtext.ScrolledText(
            control_frame, 
            width=40, 
            height=10,
            wrap=tk.WORD,
            font=('Arial', 10)
        )
        self.text_input.pack(fill=tk.BOTH, expand=True, pady=(0, 10))
        
        # File upload button
        ttk.Button(
            control_frame, 
            text="Load Text File", 
            command=self.load_file
        ).pack(fill=tk.X, pady=(0, 10))
        
        # Options frame
        options_frame = ttk.LabelFrame(control_frame, text="Options", padding="5")
        options_frame.pack(fill=tk.X, pady=(0, 10))
        
        # Width and Height
        size_frame = ttk.Frame(options_frame)
        size_frame.pack(fill=tk.X, pady=5)
        
        ttk.Label(size_frame, text="Width:").grid(row=0, column=0, sticky=tk.W)
        self.width_var = tk.StringVar(value="800")
        ttk.Entry(size_frame, textvariable=self.width_var, width=8).grid(row=0, column=1, padx=5)
        
        ttk.Label(size_frame, text="Height:").grid(row=0, column=2, sticky=tk.W, padx=(10, 0))
        self.height_var = tk.StringVar(value="400")
        ttk.Entry(size_frame, textvariable=self.height_var, width=8).grid(row=0, column=3, padx=5)
        
        # Max words
        ttk.Label(options_frame, text="Max Words:").pack(anchor=tk.W, pady=(5, 0))
        self.max_words_var = tk.StringVar(value="100")
        ttk.Entry(options_frame, textvariable=self.max_words_var, width=15).pack(anchor=tk.W, pady=(0, 5))
        
        # Background color
        color_frame = ttk.Frame(options_frame)
        color_frame.pack(fill=tk.X, pady=5)
        
        ttk.Label(color_frame, text="Background Color:").pack(side=tk.LEFT)
        self.bg_color_var = tk.StringVar(value="#FFFFFF")
        self.bg_color_button = tk.Button(
            color_frame, 
            text="  ", 
            bg=self.bg_color_var.get(),
            command=self.choose_bg_color,
            width=3,
            height=1
        )
        self.bg_color_button.pack(side=tk.RIGHT)
        
        # Colormap
        ttk.Label(options_frame, text="Color Scheme:").pack(anchor=tk.W, pady=(5, 0))
        self.colormap_var = tk.StringVar(value="viridis")
        colormap_combo = ttk.Combobox(
            options_frame, 
            textvariable=self.colormap_var,
            values=["viridis", "plasma", "inferno", "magma", "cool", "hot", "spring", "summer", "autumn", "winter"],
            state="readonly",
            width=15
        )
        colormap_combo.pack(anchor=tk.W, pady=(0, 5))
        colormap_combo.bind('<<ComboboxSelected>>', self.on_colormap_change)
        
        # Color scheme description
        self.colormap_description = tk.Label(
            options_frame, 
            text="",
            font=('Arial', 8),
            fg='gray',
            wraplength=200,
            justify=tk.LEFT
        )
        self.colormap_description.pack(anchor=tk.W, pady=(0, 5))
        
        # Shape selection
        ttk.Label(options_frame, text="Shape:").pack(anchor=tk.W, pady=(5, 0))
        self.shape_var = tk.StringVar(value="rectangle")
        shape_combo = ttk.Combobox(
            options_frame,
            textvariable=self.shape_var,
            values=["rectangle", "circle", "heart", "star", "custom"],
            state="readonly",
            width=15
        )
        shape_combo.pack(anchor=tk.W, pady=(0, 5))
        shape_combo.bind('<<ComboboxSelected>>', self.on_shape_change)
        
        # Custom mask file selection (initially hidden)
        self.mask_frame = ttk.Frame(options_frame)
        self.mask_file_var = tk.StringVar()
        
        ttk.Label(self.mask_frame, text="Mask Image:").pack(anchor=tk.W)
        mask_file_frame = ttk.Frame(self.mask_frame)
        mask_file_frame.pack(fill=tk.X, pady=2)
        
        ttk.Entry(mask_file_frame, textvariable=self.mask_file_var, width=12).pack(side=tk.LEFT, fill=tk.X, expand=True)
        ttk.Button(mask_file_frame, text="Browse", command=self.select_mask_file, width=8).pack(side=tk.RIGHT, padx=(5, 0))
        
        # Generate button
        ttk.Button(
            control_frame, 
            text="Generate Word Cloud", 
            command=self.generate_wordcloud,
            style="Accent.TButton"
        ).pack(fill=tk.X, pady=10)
        
        # Export button
        ttk.Button(
            control_frame, 
            text="Export Image", 
            command=self.export_image
        ).pack(fill=tk.X, pady=(0, 5))
        
        # Color analysis button
        ttk.Button(
            control_frame, 
            text="Analyze Colors", 
            command=self.show_color_analysis
        ).pack(fill=tk.X, pady=(0, 10))
        
        # Right panel - Display
        display_frame = ttk.LabelFrame(main_frame, text="Word Cloud Preview", padding="10")
        display_frame.grid(row=0, column=1, rowspan=2, sticky=(tk.W, tk.E, tk.N, tk.S))
        display_frame.columnconfigure(0, weight=1)
        display_frame.rowconfigure(0, weight=1)
        
        # Canvas for word cloud display
        self.canvas = tk.Canvas(
            display_frame, 
            bg='white',
            relief=tk.SUNKEN,
            borderwidth=2
        )
        self.canvas.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Scrollbars for canvas
        v_scrollbar = ttk.Scrollbar(display_frame, orient=tk.VERTICAL, command=self.canvas.yview)
        v_scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))
        self.canvas.configure(yscrollcommand=v_scrollbar.set)
        
        h_scrollbar = ttk.Scrollbar(display_frame, orient=tk.HORIZONTAL, command=self.canvas.xview)
        h_scrollbar.grid(row=1, column=0, sticky=(tk.W, tk.E))
        self.canvas.configure(xscrollcommand=h_scrollbar.set)
        
        # Initial message
        self.canvas.create_text(
            400, 200, 
            text="Enter text and click 'Generate Word Cloud' to start", 
            font=('Arial', 14), 
            fill='gray'
        )
        
        # Initialize colormap description
        self.on_colormap_change()
    
    def choose_bg_color(self):
        color = colorchooser.askcolor(title="Choose Background Color")
        if color[1]:  # If a color was chosen
            self.bg_color_var.set(color[1])
            self.bg_color_button.configure(bg=color[1])
    
    def on_shape_change(self, event=None):
        """Handle shape selection change"""
        shape = self.shape_var.get()
        if shape == "custom":
            self.mask_frame.pack(fill=tk.X, pady=(0, 5))
        else:
            self.mask_frame.pack_forget()
    
    def select_mask_file(self):
        """Open file dialog to select mask image"""
        file_path = filedialog.askopenfilename(
            title="Select Mask Image",
            filetypes=[
                ("Image files", "*.png *.jpg *.jpeg *.bmp *.gif"),
                ("PNG files", "*.png"),
                ("JPEG files", "*.jpg *.jpeg"),
                ("All files", "*.*")
            ]
        )
        
        if file_path:
            self.mask_file_var.set(file_path)
    
    def on_colormap_change(self, event=None):
        """Handle colormap selection change and show interpretation"""
        colormap_descriptions = {
            'viridis': 'Fioletowy→Niebieski→Zielony→Żółty\n(Najczęstsze słowa = żółte)',
            'plasma': 'Fioletowy→Magenta→Pomarańczowy→Żółty\n(Energetyczne, kontrastowe)',
            'inferno': 'Czarny→Czerwony→Pomarańczowy→Żółty\n(Intensywne, dramatyczne)',
            'magma': 'Czarny→Fioletowy→Czerwony→Żółty\n(Ciepłe, eleganckie)',
            'cool': 'Cyan→Magenta\n(Zimne, spokojne)',
            'hot': 'Czarny→Czerwony→Żółty→Biały\n(Gorące, uwagę zwracające)',
            'spring': 'Magenta→Żółty\n(Świeże, wiosenne)',
            'summer': 'Zielony→Żółty\n(Naturalne, letnie)',
            'autumn': 'Czerwony→Pomarańczowy→Żółty\n(Ciepłe, jesienne)',
            'winter': 'Niebieski→Cyan\n(Zimne, minimalistyczne)'
        }
        
        colormap = self.colormap_var.get()
        description = colormap_descriptions.get(colormap, '')
        self.colormap_description.config(text=description)
    
    def load_file(self):
        file_path = filedialog.askopenfilename(
            title="Select Text File",
            filetypes=[
                ("Text files", "*.txt"),
                ("All files", "*.*")
            ]
        )
        
        if file_path:
            try:
                with open(file_path, 'r', encoding='utf-8') as file:
                    content = file.read()
                    self.text_input.delete(1.0, tk.END)
                    self.text_input.insert(1.0, content)
            except Exception as e:
                messagebox.showerror("Error", f"Failed to load file: {str(e)}")
    
    def generate_wordcloud(self):
        text = self.text_input.get(1.0, tk.END).strip()
        
        if not text:
            messagebox.showwarning("Warning", "Please enter some text or load a file.")
            return
        
        try:
            # Get options
            width = int(self.width_var.get())
            height = int(self.height_var.get())
            max_words = int(self.max_words_var.get())
            bg_color = self.bg_color_var.get()
            colormap = self.colormap_var.get()
            shape = self.shape_var.get()
            
            # Generate word cloud based on shape
            if shape == "custom" and self.mask_file_var.get():
                # Use custom mask image
                self.current_wordcloud = self.generator.create_shaped_wordcloud(
                    text=text,
                    mask_image_path=self.mask_file_var.get(),
                    max_words=max_words,
                    background_color=bg_color,
                    colormap=colormap
                )
            elif shape != "rectangle":
                # Use predefined shape
                self.current_wordcloud = self.generator.create_predefined_shape_wordcloud(
                    text=text,
                    shape=shape,
                    width=width,
                    height=height,
                    max_words=max_words,
                    background_color=bg_color,
                    colormap=colormap
                )
            else:
                # Generate rectangular word cloud
                self.current_wordcloud = self.generator.generate_wordcloud(
                    text=text,
                    width=width,
                    height=height,
                    max_words=max_words,
                    background_color=bg_color,
                    colormap=colormap
                )
            
            # Display in canvas
            self.display_wordcloud()
            
        except ValueError as e:
            messagebox.showerror("Error", f"Invalid input: {str(e)}")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to generate word cloud: {str(e)}")
    
    def display_wordcloud(self):
        if self.current_wordcloud is None:
            return
        
        # Convert wordcloud to PIL Image
        wc_array = self.current_wordcloud.to_array()
        pil_image = Image.fromarray(wc_array)
        
        # Convert to PhotoImage for tkinter
        photo = ImageTk.PhotoImage(pil_image)
        
        # Clear canvas
        self.canvas.delete("all")
        
        # Add image to canvas
        self.canvas.create_image(0, 0, anchor=tk.NW, image=photo)
        self.canvas.image = photo  # Keep a reference
        
        # Configure scroll region
        self.canvas.configure(scrollregion=self.canvas.bbox("all"))
    
    def export_image(self):
        if self.current_wordcloud is None:
            messagebox.showwarning("Warning", "Please generate a word cloud first.")
            return
        
        file_path = filedialog.asksaveasfilename(
            title="Save Word Cloud",
            defaultextension=".png",
            filetypes=[
                ("PNG files", "*.png"),
                ("JPEG files", "*.jpg"),
                ("All files", "*.*")
            ]
        )
        
        if file_path:
            try:
                self.current_wordcloud.to_file(file_path)
                messagebox.showinfo("Success", f"Word cloud saved to {file_path}")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to save file: {str(e)}")
    
    def show_color_analysis(self):
        """Show detailed color analysis in a new window"""
        if self.current_wordcloud is None:
            messagebox.showwarning("Warning", "Please generate a word cloud first.")
            return
        
        # Get color analysis
        colormap = self.colormap_var.get()
        analysis = self.generator.analyze_word_colors(self.current_wordcloud, colormap)
        
        # Create new window
        analysis_window = tk.Toplevel(self.root)
        analysis_window.title("Analiza Kolorów Word Cloud")
        analysis_window.geometry("600x500")
        analysis_window.configure(bg='#f0f0f0')
        
        # Scrollable text widget
        text_frame = ttk.Frame(analysis_window, padding="10")
        text_frame.pack(fill=tk.BOTH, expand=True)
        
        text_widget = scrolledtext.ScrolledText(
            text_frame,
            wrap=tk.WORD,
            font=('Arial', 10),
            bg='white'
        )
        text_widget.pack(fill=tk.BOTH, expand=True)
        
        # Format analysis text
        analysis_text = f"""🎨 ANALIZA KOLORÓW WORD CLOUD

📊 SCHEMAT KOLORÓW: {colormap.upper()}
{'-' * 50}

📝 OPIS:
{analysis['colormap_info']['description']}

🔍 INTERPRETACJA KOLORÓW:
{analysis['colormap_info']['interpretation']}

🧠 PSYCHOLOGIA KOLORÓW:
{analysis['colormap_info']['psychology']}

✨ NAJLEPSZE ZASTOSOWANIE:
{analysis['colormap_info']['best_for']}

{'-' * 50}
📈 ANALIZA SŁÓW:

🔥 NAJCZĘSTSZE SŁOWA (najjaśniejsze kolory):
"""
        
        # Add top words
        for i, (word, freq) in enumerate(analysis['word_analysis']['highest_frequency'], 1):
            analysis_text += f"{i}. '{word}' - występuje {freq:.3f} razy\n"
        
        analysis_text += f"""
⚡ SŁOWA ŚREDNIEJ CZĘSTOTLIWOŚCI (średnie kolory):
"""
        
        # Add medium frequency words
        for word, freq in analysis['word_analysis']['medium_frequency'][:5]:
            analysis_text += f"• '{word}' - {freq:.3f}\n"
        
        analysis_text += f"""
💫 RZADKIE SŁOWA (ciemniejsze kolory):
"""
        
        # Add low frequency words
        for word, freq in analysis['word_analysis']['lowest_frequency'][:5]:
            analysis_text += f"• '{word}' - {freq:.3f}\n"
        
        analysis_text += f"""

{'-' * 50}
🎯 INTERPRETACJA WIZUALNA:

✨ Najjaśniejsze kolory → Najważniejsze tematy
⚡ Średnie kolory → Kontekst i wsparcie
💫 Najciemniejsze kolory → Szczegóły i nuanse

💡 WSKAZÓWKA:
Im jaśniejszy kolor słowa, tym częściej występuje w tekście
i tym większe ma znaczenie dla głównego tematu.
"""
        
        text_widget.insert(tk.END, analysis_text)
        text_widget.config(state=tk.DISABLED)  # Make read-only


def main():
    root = tk.Tk()
    app = WordCloudApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()