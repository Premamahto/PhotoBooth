"""
Photo Filter App - Main Entry Point
Enhanced version with modern UI and advanced features
"""
import tkinter as tk
from tkinter import filedialog, messagebox, ttk
from PIL import Image, ImageTk
import cv2
import os
from filters import apply_filter, apply_contrast, apply_saturation
from stickers import add_sticker, add_sticker_centered
from camera import capture_photo


class PhotoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Photo Filter Studio Pro")
        self.root.geometry("1200x800")
        self.root.configure(bg="#1a1a2e")
        self.image = None
        self.original_image = None
        self.filter_history = []
        self.current_filter = "None"
        
        # Create output directory if it doesn't exist
        os.makedirs("output", exist_ok=True)
        
        # Configure style
        self.setup_styles()
        
        # Create main container
        main_container = tk.Frame(root, bg="#1a1a2e")
        main_container.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Left panel - Controls
        left_panel = tk.Frame(main_container, bg="#16213e", relief=tk.RAISED, borderwidth=2)
        left_panel.pack(side=tk.LEFT, fill=tk.BOTH, padx=(0, 10), pady=0)
        
        # Right panel - Image display
        right_panel = tk.Frame(main_container, bg="#0f3460", relief=tk.RAISED, borderwidth=2)
        right_panel.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
        
        # Title in left panel
        title_frame = tk.Frame(left_panel, bg="#16213e")
        title_frame.pack(pady=15)
        
        title = tk.Label(title_frame, text="📷 Photo Filter\nStudio Pro", 
                        font=("Segoe UI", 18, "bold"), bg="#16213e", fg="#e94560")
        title.pack()
        
        # Action buttons section
        action_frame = tk.LabelFrame(left_panel, text="📸 Actions", font=("Segoe UI", 11, "bold"),
                                     bg="#16213e", fg="#e94560", padx=10, pady=10)
        action_frame.pack(fill=tk.X, padx=15, pady=10)
        
        self.create_modern_button(action_frame, "📷 Capture Photo", self.take_photo, 
                                 "#4CAF50", 0).pack(fill=tk.X, pady=3)
        self.create_modern_button(action_frame, "📁 Load Image", self.load_image, 
                                 "#2196F3", 0).pack(fill=tk.X, pady=3)
        self.create_modern_button(action_frame, "🔄 Reset Original", self.reset_image, 
                                 "#FF9800", 0).pack(fill=tk.X, pady=3)
        self.create_modern_button(action_frame, "↩️ Undo Last Filter", self.undo_filter, 
                                 "#9C27B0", 0).pack(fill=tk.X, pady=3)
        
        # Filter buttons section
        filter_frame = tk.LabelFrame(left_panel, text="🎨 Filters", font=("Segoe UI", 11, "bold"),
                                     bg="#16213e", fg="#e94560", padx=10, pady=10)
        filter_frame.pack(fill=tk.X, padx=15, pady=10)
        
        filters = [
            ("⚫ Grayscale", "grayscale", "#9E9E9E"),
            ("🌫️ Blur", "blur", "#607D8B"),
            ("☀️ Brightness", "brightness", "#FFC107"),
            ("🌅 Vintage", "vintage", "#795548"),
            ("✨ Sharpen", "sharpen", "#E91E63"),
            ("🔲 Edge Detect", "edge", "#00BCD4"),
            ("🔄 Invert", "invert", "#673AB7")
        ]
        
        for text, filter_name, color in filters:
            self.create_modern_button(filter_frame, text, 
                                     lambda f=filter_name: self.apply(f), 
                                     color, 0).pack(fill=tk.X, pady=2)
        
        # Adjustment sliders section
        adjust_frame = tk.LabelFrame(left_panel, text="⚙️ Adjustments", font=("Segoe UI", 11, "bold"),
                                     bg="#16213e", fg="#e94560", padx=10, pady=10)
        adjust_frame.pack(fill=tk.X, padx=15, pady=10)
        
        # Contrast slider
        tk.Label(adjust_frame, text="Contrast:", bg="#16213e", fg="white", 
                font=("Segoe UI", 9)).pack(anchor=tk.W)
        self.contrast_var = tk.DoubleVar(value=1.0)
        contrast_slider = ttk.Scale(adjust_frame, from_=0.5, to=2.0, orient=tk.HORIZONTAL,
                                   variable=self.contrast_var, command=self.apply_adjustments)
        contrast_slider.pack(fill=tk.X, pady=(0, 10))
        
        # Saturation slider
        tk.Label(adjust_frame, text="Saturation:", bg="#16213e", fg="white",
                font=("Segoe UI", 9)).pack(anchor=tk.W)
        self.saturation_var = tk.DoubleVar(value=1.0)
        saturation_slider = ttk.Scale(adjust_frame, from_=0.0, to=2.0, orient=tk.HORIZONTAL,
                                     variable=self.saturation_var, command=self.apply_adjustments)
        saturation_slider.pack(fill=tk.X, pady=(0, 5))
        
        # Sticker buttons section
        sticker_frame = tk.LabelFrame(left_panel, text="😎 Stickers", font=("Segoe UI", 11, "bold"),
                                      bg="#16213e", fg="#e94560", padx=10, pady=10)
        sticker_frame.pack(fill=tk.X, padx=15, pady=10)
        
        stickers = [
            ("😎 Sunglasses", "sunglasses", "#E91E63"),
            ("🎩 Hat", "hat", "#9C27B0"),
            ("❤️ Heart", "heart", "#F44336"),
            ("⭐ Star", "star", "#FFC107")
        ]
        
        for text, sticker_name, color in stickers:
            self.create_modern_button(sticker_frame, text,
                                     lambda s=sticker_name: self.add_sticker_to_image(s),
                                     color, 0).pack(fill=tk.X, pady=2)
        
        # Save button
        save_frame = tk.Frame(left_panel, bg="#16213e")
        save_frame.pack(fill=tk.X, padx=15, pady=15)
        self.create_modern_button(save_frame, "💾 Save Image", self.save, 
                                 "#4CAF50", 0).pack(fill=tk.X)
        
        # Right panel - Image display
        display_frame = tk.Frame(right_panel, bg="#0f3460")
        display_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Info bar
        info_frame = tk.Frame(display_frame, bg="#16213e", height=40)
        info_frame.pack(fill=tk.X, pady=(0, 10))
        info_frame.pack_propagate(False)
        
        self.info_label = tk.Label(info_frame, text="Current Filter: None", 
                                   font=("Segoe UI", 10, "bold"), bg="#16213e", fg="#e94560")
        self.info_label.pack(side=tk.LEFT, padx=10, pady=5)
        
        self.size_label = tk.Label(info_frame, text="No image loaded", 
                                   font=("Segoe UI", 9), bg="#16213e", fg="#ffffff")
        self.size_label.pack(side=tk.RIGHT, padx=10, pady=5)
        
        # Preview canvas with border
        canvas_container = tk.Frame(display_frame, bg="#000000", relief=tk.SUNKEN, borderwidth=3)
        canvas_container.pack(fill=tk.BOTH, expand=True)
        
        self.canvas = tk.Label(canvas_container, bg="#2a2a3e", text="📷\n\nNo Image Loaded\n\nCapture or load a photo to begin",
                              font=("Segoe UI", 16), fg="#666666")
        self.canvas.pack(fill=tk.BOTH, expand=True, padx=2, pady=2)
        
        # Status bar at bottom
        status_frame = tk.Frame(display_frame, bg="#16213e", height=35)
        status_frame.pack(fill=tk.X, pady=(10, 0))
        status_frame.pack_propagate(False)
        
        self.status = tk.Label(status_frame, text="🟢 Ready - Take or load a photo to begin", 
                              font=("Segoe UI", 9), bg="#16213e", fg="#4CAF50", anchor=tk.W)
        self.status.pack(fill=tk.BOTH, padx=10, pady=5)
    
    def setup_styles(self):
        """Setup ttk styles for modern look"""
        style = ttk.Style()
        style.theme_use('clam')
        style.configure("TScale", background="#16213e", troughcolor="#0f3460", 
                       borderwidth=0, lightcolor="#e94560", darkcolor="#e94560")
    
    def create_modern_button(self, parent, text, command, color, row):
        """Create a modern styled button"""
        btn = tk.Button(parent, text=text, command=command, 
                       bg=color, fg="white", font=("Segoe UI", 10, "bold"),
                       relief=tk.FLAT, cursor="hand2", padx=10, pady=8,
                       activebackground=self.lighten_color(color),
                       activeforeground="white")
        btn.bind("<Enter>", lambda e: btn.config(bg=self.lighten_color(color)))
        btn.bind("<Leave>", lambda e: btn.config(bg=color))
        return btn
    
    def lighten_color(self, color):
        """Lighten a hex color for hover effect"""
        color_map = {
            "#4CAF50": "#66BB6A", "#2196F3": "#42A5F5", "#FF9800": "#FFA726",
            "#9C27B0": "#AB47BC", "#9E9E9E": "#BDBDBD", "#607D8B": "#78909C",
            "#FFC107": "#FFD54F", "#795548": "#8D6E63", "#E91E63": "#EC407A",
            "#00BCD4": "#26C6DA", "#673AB7": "#7E57C2", "#F44336": "#EF5350"
        }
        return color_map.get(color, color)
    
    def take_photo(self):
        """Capture photo from webcam"""
        self.status.config(text="📷 Opening camera... Press SPACE to capture", fg="#FFC107")
        self.root.update()
        
        captured = capture_photo()
        if captured is not None:
            self.image = captured
            self.original_image = captured.copy()
            self.filter_history = []
            self.current_filter = "None"
            self.reset_sliders()
            self.show()
            self.status.config(text="✅ Photo captured successfully!", fg="#4CAF50")
        else:
            self.status.config(text="❌ Failed to capture photo", fg="#F44336")
    
    def load_image(self):
        """Load image from file"""
        file_path = filedialog.askopenfilename(
            title="Select an image",
            filetypes=[("Image files", "*.jpg *.jpeg *.png *.bmp"), ("All files", "*.*")]
        )
        if file_path:
            img = cv2.imread(file_path)
            if img is not None:
                self.image = img
                self.original_image = img.copy()
                self.filter_history = []
                self.current_filter = "None"
                self.reset_sliders()
                self.show()
                self.status.config(text=f"✅ Loaded: {os.path.basename(file_path)}", fg="#4CAF50")
            else:
                messagebox.showerror("Error", "Failed to load image")
                self.status.config(text="❌ Failed to load image", fg="#F44336")
    
    def reset_image(self):
        """Reset to original image"""
        if self.original_image is not None:
            self.image = self.original_image.copy()
            self.filter_history = []
            self.current_filter = "None"
            self.reset_sliders()
            self.show()
            self.status.config(text="🔄 Image reset to original", fg="#FF9800")
        else:
            self.status.config(text="⚠️ No image to reset", fg="#FFC107")
    
    def undo_filter(self):
        """Undo the last applied filter"""
        if self.filter_history:
            self.image = self.filter_history.pop()
            self.show()
            self.status.config(text="↩️ Undid last filter", fg="#9C27B0")
        else:
            self.status.config(text="⚠️ No filters to undo", fg="#FFC107")
    
    def reset_sliders(self):
        """Reset adjustment sliders to default"""
        self.contrast_var.set(1.0)
        self.saturation_var.set(1.0)
    
    def apply_adjustments(self, event=None):
        """Apply contrast and saturation adjustments"""
        if self.original_image is not None:
            # Start with current image (with filters applied)
            temp_img = self.image.copy()
            
            # Apply contrast
            contrast = self.contrast_var.get()
            if contrast != 1.0:
                temp_img = apply_contrast(temp_img, contrast)
            
            # Apply saturation
            saturation = self.saturation_var.get()
            if saturation != 1.0:
                temp_img = apply_saturation(temp_img, saturation)
            
            # Show without saving to history
            self.show_temp(temp_img)
    
    def apply(self, filter_name):
        """Apply filter to current image"""
        if self.image is not None:
            # Save current state to history
            self.filter_history.append(self.image.copy())
            
            # Apply filter
            self.image = apply_filter(self.image, filter_name)
            self.current_filter = filter_name.capitalize()
            self.show()
            self.status.config(text=f"✨ Applied {filter_name} filter", fg="#E91E63")
        else:
            self.status.config(text="⚠️ Please capture or load an image first", fg="#FFC107")
    
    def add_sticker_to_image(self, sticker_name):
        """Add sticker to current image"""
        if self.image is not None:
            sticker_path = f"stickers/{sticker_name}.png"
            if os.path.exists(sticker_path):
                # Save current state to history
                self.filter_history.append(self.image.copy())
                
                # Position stickers at different locations
                positions = {
                    "sunglasses": (150, 100, 0.3),
                    "hat": (120, 20, 0.35),
                    "heart": (50, 50, 0.2),
                    "star": (200, 200, 0.25)
                }
                x, y, scale = positions.get(sticker_name, (100, 100, 0.3))
                self.image = add_sticker(self.image, sticker_path, x, y, scale)
                self.show()
                self.status.config(text=f"😎 Added {sticker_name} sticker", fg="#9C27B0")
            else:
                self.status.config(text=f"❌ Sticker not found: {sticker_path}", fg="#F44336")
        else:
            self.status.config(text="⚠️ Please capture or load an image first", fg="#FFC107")
    
    def show(self):
        """Display current image on canvas"""
        if self.image is not None:
            # Apply adjustments for display
            display_img = self.image.copy()
            
            contrast = self.contrast_var.get()
            if contrast != 1.0:
                display_img = apply_contrast(display_img, contrast)
            
            saturation = self.saturation_var.get()
            if saturation != 1.0:
                display_img = apply_saturation(display_img, saturation)
            
            # Resize image to fit canvas while maintaining aspect ratio
            height, width = display_img.shape[:2]
            max_width, max_height = 800, 600
            
            scale = min(max_width / width, max_height / height)
            new_width = int(width * scale)
            new_height = int(height * scale)
            
            display_img = cv2.resize(display_img, (new_width, new_height))
            
            # Convert to RGB for display
            rgb = cv2.cvtColor(display_img, cv2.COLOR_BGR2RGB)
            img = ImageTk.PhotoImage(Image.fromarray(rgb))
            self.canvas.configure(image=img, text="", bg="#000000")
            self.canvas.image = img
            
            # Update info labels
            self.info_label.config(text=f"Current Filter: {self.current_filter}")
            self.size_label.config(text=f"Size: {width}x{height}px")
    
    def show_temp(self, temp_img):
        """Display temporary image (for slider adjustments)"""
        if temp_img is not None:
            # Resize image to fit canvas while maintaining aspect ratio
            height, width = temp_img.shape[:2]
            max_width, max_height = 800, 600
            
            scale = min(max_width / width, max_height / height)
            new_width = int(width * scale)
            new_height = int(height * scale)
            
            display_img = cv2.resize(temp_img, (new_width, new_height))
            
            # Convert to RGB for display
            rgb = cv2.cvtColor(display_img, cv2.COLOR_BGR2RGB)
            img = ImageTk.PhotoImage(Image.fromarray(rgb))
            self.canvas.configure(image=img, text="", bg="#000000")
            self.canvas.image = img
    
    def save(self):
        """Save current image to file"""
        if self.image is not None:
            # Generate filename with timestamp
            from datetime import datetime
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"output/photo_{timestamp}.jpg"
            
            cv2.imwrite(filename, self.image)
            self.status.config(text=f"Saved as {filename}")
            messagebox.showinfo("Success", f"Image saved as {filename}")
        else:
            self.status.config(text="No image to save")


if __name__ == "__main__":
    root = tk.Tk()
    app = PhotoApp(root)
    root.mainloop()
