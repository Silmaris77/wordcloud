"""
Word Cloud Generator Module
Core functionality for generating word clouds from text.
"""

from wordcloud import WordCloud
import matplotlib.pyplot as plt
import numpy as np
from collections import Counter
import re
import string
import math


class WordCloudGenerator:
    def __init__(self):
        self.default_stopwords = {
            # English stopwords
            'i', 'me', 'my', 'myself', 'we', 'our', 'ours', 'ourselves', 'you', 'your', 'yours',
            'yourself', 'yourselves', 'he', 'him', 'his', 'himself', 'she', 'her', 'hers',
            'herself', 'it', 'its', 'itself', 'they', 'them', 'their', 'theirs', 'themselves',
            'what', 'which', 'who', 'whom', 'this', 'that', 'these', 'those', 'am', 'is', 'are',
            'was', 'were', 'be', 'been', 'being', 'have', 'has', 'had', 'having', 'do', 'does',
            'did', 'doing', 'a', 'an', 'the', 'and', 'but', 'if', 'or', 'because', 'as', 'until',
            'while', 'of', 'at', 'by', 'for', 'with', 'through', 'during', 'before', 'after',
            'above', 'below', 'up', 'down', 'in', 'out', 'on', 'off', 'over', 'under', 'again',
            'further', 'then', 'once', 'here', 'there', 'when', 'where', 'why', 'how', 'all',
            'any', 'both', 'each', 'few', 'more', 'most', 'other', 'some', 'such', 'no', 'nor',
            'not', 'only', 'own', 'same', 'so', 'than', 'too', 'very', 'can', 'will', 'just',
            'should', 'now',
            # Polish stopwords
            'i', 'w', 'na', 'z', 'o', 'do', 'się', 'że', 'to', 'a', 'ale', 'czy', 'dla', 'gdy',
            'już', 'lub', 'nie', 'od', 'po', 'pod', 'oraz', 'przez', 'za', 'jako', 'też', 'może',
            'można', 'gdzie', 'która', 'które', 'który', 'tym', 'tej', 'ten', 'ta', 'te', 'jego',
            'jej', 'ich', 'mi', 'ci', 'go', 'ją', 'mu', 'im', 'nas', 'was', 'ze', 'bo', 'by',
            'być', 'ma', 'są', 'jest', 'będzie', 'byli', 'była', 'było', 'były', 'mieć', 'wie',
            'wiem', 'wie', 'wiemy', 'wiecie', 'wiedzą'
        }
    
    def preprocess_text(self, text, custom_stopwords=None):
        """
        Preprocess text by cleaning and removing stopwords.
        """
        # Convert to lowercase
        text = text.lower()
        
        # Remove punctuation and numbers
        text = re.sub(r'[^\w\s]', ' ', text)
        text = re.sub(r'\d+', ' ', text)
        
        # Split into words
        words = text.split()
        
        # Remove stopwords
        stopwords = self.default_stopwords.copy()
        if custom_stopwords:
            stopwords.update(custom_stopwords)
        
        filtered_words = [word for word in words if word not in stopwords and len(word) > 2]
        
        return ' '.join(filtered_words)
    
    def generate_wordcloud(self, text, width=800, height=400, max_words=100, 
                          background_color='white', colormap='viridis', 
                          custom_stopwords=None, font_path=None):
        """
        Generate a word cloud from the given text.
        
        Args:
            text (str): Input text
            width (int): Width of the word cloud
            height (int): Height of the word cloud
            max_words (int): Maximum number of words to include
            background_color (str): Background color
            colormap (str): Color scheme for words
            custom_stopwords (set): Additional stopwords to exclude
            font_path (str): Path to custom font file
            
        Returns:
            WordCloud: Generated word cloud object
        """
        
        if not text or not text.strip():
            raise ValueError("Text cannot be empty")
        
        # Preprocess text
        processed_text = self.preprocess_text(text, custom_stopwords)
        
        if not processed_text:
            raise ValueError("No valid words found after preprocessing")
        
        # Create WordCloud object
        wordcloud_params = {
            'width': width,
            'height': height,
            'max_words': max_words,
            'background_color': background_color,
            'colormap': colormap,
            'relative_scaling': 0.5,
            'min_font_size': 10,
            'max_font_size': 100,
            'prefer_horizontal': 0.7,
            'scale': 1
        }
        
        if font_path and font_path.strip():
            wordcloud_params['font_path'] = font_path
        
        # Generate word cloud
        wordcloud = WordCloud(**wordcloud_params).generate(processed_text)
        
        return wordcloud
    
    def get_word_frequencies(self, text, top_n=50):
        """
        Get word frequencies from text.
        
        Args:
            text (str): Input text
            top_n (int): Number of top words to return
            
        Returns:
            dict: Dictionary with word frequencies
        """
        processed_text = self.preprocess_text(text)
        words = processed_text.split()
        
        counter = Counter(words)
        return dict(counter.most_common(top_n))
    
    def explain_colormap_meaning(self, colormap):
        """
        Explain the meaning and interpretation of different colormaps.
        
        Args:
            colormap (str): Name of the colormap
            
        Returns:
            dict: Dictionary with colormap interpretation details
        """
        colormap_info = {
            'viridis': {
                'description': 'Perceptually uniform colormap from purple to yellow',
                'interpretation': 'Purple (low frequency) → Blue → Green → Yellow (high frequency)',
                'psychology': 'Professional, scientific, good for data visualization',
                'best_for': 'Academic texts, research papers, technical documentation'
            },
            'plasma': {
                'description': 'High contrast colormap with vibrant colors',
                'interpretation': 'Dark purple (low) → Pink → Orange → Yellow (high)',
                'psychology': 'Energetic, attention-grabbing, modern',
                'best_for': 'Marketing texts, creative content, presentations'
            },
            'inferno': {
                'description': 'Fire-like colormap from black to yellow',
                'interpretation': 'Black (lowest) → Dark red → Orange → Yellow (highest)',
                'psychology': 'Intense, dramatic, powerful',
                'best_for': 'Emotional content, storytelling, dramatic presentations'
            },
            'cool': {
                'description': 'Cool tones from cyan to magenta',
                'interpretation': 'Cyan (low frequency) → Blue → Purple → Magenta (high)',
                'psychology': 'Calm, trustworthy, professional',
                'best_for': 'Business documents, healthcare, technology'
            },
            'hot': {
                'description': 'Heat-based colormap',
                'interpretation': 'Black (lowest) → Red → Orange → Yellow → White (highest)',
                'psychology': 'Urgent, attention-demanding, energetic',
                'best_for': 'Emergency content, alerts, high-impact messages'
            }
        }
        
        return colormap_info.get(colormap, {
            'description': 'Standard colormap',
            'interpretation': 'Dark colors = low frequency, Light colors = high frequency',
            'psychology': 'Neutral emotional impact',
            'best_for': 'General purpose use'
        })
    
    def analyze_word_colors(self, wordcloud, colormap='viridis'):
        """
        Analyze the color distribution in a word cloud.
        
        Args:
            wordcloud: WordCloud object
            colormap (str): Colormap used
            
        Returns:
            dict: Analysis of color meanings
        """
        frequencies = wordcloud.words_
        colormap_info = self.explain_colormap_meaning(colormap)
        
        # Sort words by frequency
        sorted_words = sorted(frequencies.items(), key=lambda x: x[1], reverse=True)
        
        analysis = {
            'colormap_info': colormap_info,
            'word_analysis': {
                'highest_frequency': sorted_words[:5] if sorted_words else [],
                'medium_frequency': sorted_words[5:15] if len(sorted_words) > 5 else [],
                'lowest_frequency': sorted_words[-5:] if len(sorted_words) > 5 else []
            },
            'color_interpretation': {
                'brightest_colors': 'Represent the most frequent and important words',
                'medium_colors': 'Show moderately important terms',
                'darkest_colors': 'Indicate less frequent but potentially significant words'
            }
        }
        
        return analysis
    
    def save_wordcloud(self, wordcloud, filename):
        """
        Save word cloud to file.
        
        Args:
            wordcloud: WordCloud object
            filename (str): Output filename
        """
        wordcloud.to_file(filename)
    
    def create_shaped_wordcloud(self, text, mask_image_path, **kwargs):
        """
        Create a word cloud with custom shape based on a mask image.
        
        Args:
            text (str): Input text
            mask_image_path (str): Path to mask image
            **kwargs: Additional WordCloud parameters
            
        Returns:
            WordCloud: Generated shaped word cloud
        """
        try:
            from PIL import Image
            import numpy as np
            
            # Load and process mask image
            mask_image = Image.open(mask_image_path)
            mask_array = np.array(mask_image)
            
            # Convert to grayscale if needed
            if len(mask_array.shape) == 3:
                mask_array = mask_array[:, :, 0]
            
            # Invert mask (white areas will contain text)
            mask_array = 255 - mask_array
            
            # Generate word cloud with mask
            processed_text = self.preprocess_text(text)
            
            wordcloud_params = {
                'mask': mask_array,
                'max_words': kwargs.get('max_words', 100),
                'background_color': kwargs.get('background_color', 'white'),
                'colormap': kwargs.get('colormap', 'viridis'),
                'relative_scaling': 0.5,
                'min_font_size': 10
            }
            
            wordcloud = WordCloud(**wordcloud_params).generate(processed_text)
            return wordcloud
            
        except ImportError:
            raise ImportError("PIL (Pillow) is required for shaped word clouds")
        except Exception as e:
            raise Exception(f"Error creating shaped word cloud: {str(e)}")
    
    def create_predefined_shape_wordcloud(self, text, shape, width=800, height=400, **kwargs):
        """
        Create a word cloud with predefined shapes (circle, heart, star).
        
        Args:
            text (str): Input text
            shape (str): Shape name ('circle', 'heart', 'star')
            width (int): Width of the mask
            height (int): Height of the mask
            **kwargs: Additional WordCloud parameters
            
        Returns:
            WordCloud: Generated shaped word cloud
        """
        try:
            # Generate mask for the specified shape
            if shape == "circle":
                mask_array = self._create_circle_mask(width, height)
            elif shape == "heart":
                mask_array = self._create_heart_mask(width, height)
            elif shape == "star":
                mask_array = self._create_star_mask(width, height)
            else:
                raise ValueError(f"Unknown shape: {shape}")
            
            # Generate word cloud with mask
            processed_text = self.preprocess_text(text)
            
            if not processed_text:
                raise ValueError("No valid words found after preprocessing")
            
            wordcloud_params = {
                'mask': mask_array,
                'max_words': kwargs.get('max_words', 100),
                'background_color': kwargs.get('background_color', 'white'),
                'colormap': kwargs.get('colormap', 'viridis'),
                'relative_scaling': 0.5,
                'min_font_size': 8,
                'max_font_size': 80,
                'prefer_horizontal': 0.7,
                'scale': 1
            }
            
            wordcloud = WordCloud(**wordcloud_params).generate(processed_text)
            return wordcloud
            
        except Exception as e:
            raise Exception(f"Error creating {shape} word cloud: {str(e)}")
    
    def _create_circle_mask(self, width, height):
        """Create a circular mask"""
        mask = np.zeros((height, width), dtype=np.uint8)
        center_x, center_y = width // 2, height // 2
        radius = min(center_x, center_y) - 10
        
        y, x = np.ogrid[:height, :width]
        mask_condition = (x - center_x) ** 2 + (y - center_y) ** 2 <= radius ** 2
        mask[mask_condition] = 255
        
        return 255 - mask  # Invert for wordcloud
    
    def _create_heart_mask(self, width, height):
        """Create a heart-shaped mask"""
        mask = np.zeros((height, width), dtype=np.uint8)
        center_x, center_y = width // 2, height // 2 + height // 8
        scale = min(width, height) / 400  # Scale factor
        
        for y in range(height):
            for x in range(width):
                # Normalize coordinates
                nx = (x - center_x) / scale
                ny = (center_y - y) / scale
                
                # Heart equation: (x^2 + y^2 - 1)^3 - x^2 * y^3 <= 0
                heart_eq = (nx**2 + ny**2 - 1)**3 - nx**2 * ny**3
                if heart_eq <= 0 and nx**2 + ny**2 <= 4:  # Add size constraint
                    mask[y, x] = 255
        
        return 255 - mask  # Invert for wordcloud
    
    def _create_star_mask(self, width, height):
        """Create a star-shaped mask"""
        mask = np.zeros((height, width), dtype=np.uint8)
        center_x, center_y = width // 2, height // 2
        outer_radius = min(center_x, center_y) - 20
        inner_radius = outer_radius * 0.4
        num_points = 5
        
        # Generate star points
        angles = np.linspace(0, 2 * np.pi, num_points * 2, endpoint=False)
        points = []
        
        for i, angle in enumerate(angles):
            if i % 2 == 0:  # Outer points
                radius = outer_radius
            else:  # Inner points
                radius = inner_radius
            
            x = center_x + radius * np.cos(angle - np.pi/2)
            y = center_y + radius * np.sin(angle - np.pi/2)
            points.append((int(x), int(y)))
        
        # Fill the star shape
        from PIL import Image, ImageDraw
        
        # Create PIL image for easier polygon drawing
        pil_mask = Image.new('L', (width, height), 0)
        draw = ImageDraw.Draw(pil_mask)
        draw.polygon(points, fill=255)
        
        # Convert back to numpy array
        mask = np.array(pil_mask)
        
        return 255 - mask  # Invert for wordcloud


# Example usage and testing functions
def test_wordcloud_generator():
    """Test function for the WordCloudGenerator class."""
    
    sample_text = """
    Python is a high-level, interpreted programming language with dynamic semantics. 
    Its high-level built in data structures, combined with dynamic typing and dynamic binding, 
    make it very attractive for Rapid Application Development, as well as for use as a 
    scripting or glue language to connect existing components together.
    """
    
    generator = WordCloudGenerator()
    
    # Test basic word cloud generation
    wordcloud = generator.generate_wordcloud(
        text=sample_text,
        width=800,
        height=400,
        max_words=50,
        background_color='white',
        colormap='viridis'
    )
    
    print("Word cloud generated successfully!")
    
    # Test word frequencies
    frequencies = generator.get_word_frequencies(sample_text, top_n=10)
    print("Top 10 words:", frequencies)
    
    return wordcloud


if __name__ == "__main__":
    # Run test
    test_wordcloud = test_wordcloud_generator()