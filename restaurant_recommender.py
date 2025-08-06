import pandas as pd
import numpy as np
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.feature_extraction.text import TfidfVectorizer
import warnings
warnings.filterwarnings('ignore')

class RestaurantRecommendationSystem:
    def __init__(self):
        self.data = None
        self.processed_data = None
        self.label_encoders = {}
        self.scaler = StandardScaler()
        self.tfidf_vectorizer = TfidfVectorizer(stop_words='english', max_features=100)
        self.similarity_matrix = None
        
    def load_data(self, data_path=None):
        """Load restaurant data from CSV or create sample data"""
        if data_path:
            self.data = pd.read_csv(data_path)
        else:
            # Try to load the real dataset first
            try:
                self.data = pd.read_csv('Dataset .csv')
                print(f"Loaded real restaurant dataset with {len(self.data)} restaurants")
                # Map the real dataset columns to our expected format
                self.data = self._map_real_dataset_columns(self.data)
            except FileNotFoundError:
                print("Real dataset not found, creating sample data...")
                self.data = self._create_sample_data()
        
        print(f"Final dataset: {len(self.data)} restaurants")
        return self.data
    
    def _create_sample_data(self):
        """Create sample restaurant data for demonstration"""
        np.random.seed(42)
        
        cuisines = ['Italian', 'Chinese', 'Indian', 'Mexican', 'American', 'Japanese', 'Thai', 'French', 'Mediterranean', 'Korean']
        price_ranges = ['$ (Under $25)', '$$ ($25-$50)', '$$$ ($50-$100)', '$$$$ ($100+)']
        locations = ['Downtown', 'Uptown', 'Midtown', 'Suburbs', 'Waterfront']
        
        restaurants = []
        for i in range(100):
            restaurant = {
                'restaurant_id': i + 1,
                'name': f'Restaurant {i + 1}',
                'cuisine': np.random.choice(cuisines),
                'price_range': np.random.choice(price_ranges),
                'location': np.random.choice(locations),
                'rating': round(np.random.uniform(3.0, 5.0), 1),
                'review_count': np.random.randint(10, 1000),
                'delivery_time': np.random.randint(20, 60),
                'vegetarian_friendly': np.random.choice([True, False]),
                'outdoor_seating': np.random.choice([True, False]),
                'description': f'A wonderful {np.random.choice(cuisines).lower()} restaurant with great ambiance'
            }
            restaurants.append(restaurant)
        
        return pd.DataFrame(restaurants)
    
    def _map_real_dataset_columns(self, df):
        """Map real dataset columns to our expected format"""
        mapped_data = pd.DataFrame()
        
        # Map the columns from your real dataset to our expected format
        column_mapping = {
            'Restaurant ID': 'restaurant_id',
            'Restaurant Name': 'name',
            'City': 'location',
            'Cuisines': 'cuisine',
            'Aggregate rating': 'rating',
            'Votes': 'review_count',
            'Price range': 'price_range',
            'Currency': 'currency',
            'Average Cost for two': 'average_cost'
        }
        
        # Apply the mapping
        for real_col, our_col in column_mapping.items():
            if real_col in df.columns:
                mapped_data[our_col] = df[real_col]
        
        # Handle missing columns with defaults or derived values
        if 'restaurant_id' not in mapped_data.columns:
            mapped_data['restaurant_id'] = range(1, len(df) + 1)
        
        if 'name' not in mapped_data.columns:
            mapped_data['name'] = df.get('Restaurant Name', f'Restaurant {range(1, len(df) + 1)}')
        
        # Process cuisine - take first cuisine if multiple are listed
        if 'cuisine' in mapped_data.columns:
            mapped_data['cuisine'] = mapped_data['cuisine'].astype(str).str.split(',').str[0].str.strip()
            # Handle missing cuisines
            mapped_data['cuisine'] = mapped_data['cuisine'].fillna('International')
        else:
            mapped_data['cuisine'] = 'International'
        
        # Process price range - convert numeric to categorical with actual currency
        if 'price_range' in mapped_data.columns and 'currency' in mapped_data.columns:
            mapped_data['price_range'] = mapped_data.apply(
                lambda row: self._convert_price_range_with_currency(row['price_range'], row['currency']), axis=1
            )
        elif 'price_range' in mapped_data.columns:
            mapped_data['price_range'] = mapped_data['price_range'].apply(self._convert_price_range)
        else:
            mapped_data['price_range'] = '$$'
        
        # Keep currency information for display
        if 'currency' not in mapped_data.columns:
            mapped_data['currency'] = 'Dollar($)'
        
        # Keep average cost information
        if 'average_cost' not in mapped_data.columns:
            mapped_data['average_cost'] = np.random.randint(20, 200, len(mapped_data))
        
        # Handle location
        if 'location' not in mapped_data.columns:
            mapped_data['location'] = df.get('City', 'Unknown')
        
        # Handle rating - ensure it's numeric
        if 'rating' in mapped_data.columns:
            mapped_data['rating'] = pd.to_numeric(mapped_data['rating'], errors='coerce')
            mapped_data['rating'] = mapped_data['rating'].fillna(3.5)
        else:
            mapped_data['rating'] = 3.5
        
        # Handle review count
        if 'review_count' not in mapped_data.columns:
            mapped_data['review_count'] = np.random.randint(10, 500, len(mapped_data))
        
        # Add missing columns with reasonable defaults
        mapped_data['delivery_time'] = np.random.randint(20, 60, len(mapped_data))
        
        # Use table booking and online delivery info if available
        if 'Has Table booking' in df.columns:
            mapped_data['vegetarian_friendly'] = df['Has Table booking'].map({'Yes': True, 'No': False}).fillna(False)
        else:
            mapped_data['vegetarian_friendly'] = np.random.choice([True, False], len(mapped_data))
        
        if 'Has Online delivery' in df.columns:
            mapped_data['outdoor_seating'] = df['Has Online delivery'].map({'Yes': True, 'No': False}).fillna(False)
        else:
            mapped_data['outdoor_seating'] = np.random.choice([True, False], len(mapped_data))
        
        # Create description from available info
        if 'cuisine' in mapped_data.columns and 'location' in mapped_data.columns:
            mapped_data['description'] = mapped_data.apply(
                lambda row: f"A {row['cuisine'].lower()} restaurant located in {row['location']}", axis=1
            )
        else:
            mapped_data['description'] = 'A great restaurant with excellent food and service'
        
        return mapped_data
    
    def _convert_price_range_with_currency(self, price_val, currency):
        """Convert numeric price range to descriptive categories"""
        if pd.isna(price_val):
            price_level = 2
        else:
            try:
                price_level = int(float(price_val))
            except (ValueError, TypeError):
                price_level = 2
        
        # Map to descriptive price ranges
        price_ranges = {
            1: '$ (Under $25)',
            2: '$$ ($25-$50)',
            3: '$$$ ($50-$100)',
            4: '$$$$ ($100+)'
        }
        
        return price_ranges.get(price_level, '$$ ($25-$50)')
    
    def _extract_currency_symbol(self, currency_str):
        """Extract currency symbol from currency string"""
        if pd.isna(currency_str):
            return '$'
        
        currency_str = str(currency_str)
        
        # Common currency mappings
        currency_mappings = {
            'Dollar': '$',
            'Brazilian Real': 'R$',
            'Botswana Pula': 'P',
            'Indian Rupees': '₹',
            'Euro': '€',
            'Pound': '£',
            'Yen': '¥',
            'Yuan': '¥',
            'Won': '₩',
            'Peso': '$',
            'Rand': 'R',
            'Dirham': 'د.إ',
            'Riyal': 'ر.س',
            'Lira': '₺',
            'Franc': 'Fr',
            'Krona': 'kr',
            'Rupiah': 'Rp'
        }
        
        # Try to find currency symbol in parentheses first
        import re
        symbol_match = re.search(r'\(([^)]+)\)', currency_str)
        if symbol_match:
            return symbol_match.group(1)
        
        # Try to match currency name
        for currency_name, symbol in currency_mappings.items():
            if currency_name.lower() in currency_str.lower():
                return symbol
        
        # Default to dollar if no match found
        return '$'
    
    def _convert_price_range(self, price_val):
        """Convert numeric price range to descriptive categories (fallback method)"""
        if pd.isna(price_val):
            return '$$ ($25-$50)'
        
        try:
            price_num = float(price_val)
            price_ranges = {
                1: '$ (Under $25)',
                2: '$$ ($25-$50)',
                3: '$$$ ($50-$100)',
                4: '$$$$ ($100+)'
            }
            return price_ranges.get(int(price_num), '$$ ($25-$50)')
        except (ValueError, TypeError):
            return '$$ ($25-$50)'
    
    def preprocess_data(self):
        """Preprocess the dataset by handling missing values and encoding categorical variables"""
        print("Starting data preprocessing...")
        
        # Make a copy for processing
        self.processed_data = self.data.copy()
        
        # Handle missing values
        numeric_columns = ['rating', 'review_count', 'delivery_time']
        for col in numeric_columns:
            if col in self.processed_data.columns:
                self.processed_data[col].fillna(self.processed_data[col].median(), inplace=True)
        
        categorical_columns = ['cuisine', 'price_range', 'location']
        for col in categorical_columns:
            if col in self.processed_data.columns:
                self.processed_data[col].fillna(self.processed_data[col].mode()[0], inplace=True)
        
        # Encode categorical variables
        for col in categorical_columns:
            if col in self.processed_data.columns:
                le = LabelEncoder()
                self.processed_data[f'{col}_encoded'] = le.fit_transform(self.processed_data[col])
                self.label_encoders[col] = le
        
        # Convert boolean columns to numeric
        boolean_columns = ['vegetarian_friendly', 'outdoor_seating']
        for col in boolean_columns:
            if col in self.processed_data.columns:
                self.processed_data[col] = self.processed_data[col].astype(int)
        
        # Create feature matrix for similarity calculation
        feature_columns = ['cuisine_encoded', 'price_range_encoded', 'location_encoded', 
                          'rating', 'vegetarian_friendly', 'outdoor_seating']
        
        # Ensure all feature columns exist
        available_features = [col for col in feature_columns if col in self.processed_data.columns]
        
        if available_features:
            # Normalize numerical features
            self.processed_data[available_features] = self.scaler.fit_transform(
                self.processed_data[available_features]
            )
        
        print("Data preprocessing completed!")
        print(f"Processed data shape: {self.processed_data.shape}")
        return self.processed_data
    
    def build_similarity_matrix(self):
        """Build similarity matrix for content-based filtering"""
        print("Building similarity matrix...")
        
        # Features for similarity calculation
        feature_columns = ['cuisine_encoded', 'price_range_encoded', 'location_encoded', 
                          'rating', 'vegetarian_friendly', 'outdoor_seating']
        
        available_features = [col for col in feature_columns if col in self.processed_data.columns]
        
        if available_features:
            feature_matrix = self.processed_data[available_features].values
            self.similarity_matrix = cosine_similarity(feature_matrix)
        
        print("Similarity matrix built successfully!")
        return self.similarity_matrix
    
    def get_recommendations(self, user_preferences, top_n=5):
        """
        Get restaurant recommendations based on user preferences
        
        Args:
            user_preferences (dict): Dictionary containing user preferences
            top_n (int): Number of recommendations to return
        
        Returns:
            pandas.DataFrame: Top recommended restaurants
        """
        print(f"Generating {top_n} recommendations based on user preferences...")
        
        # Create user preference vector
        user_vector = self._create_user_vector(user_preferences)
        
        # Calculate similarity with all restaurants
        restaurant_features = self._get_restaurant_features()
        similarities = cosine_similarity([user_vector], restaurant_features)[0]
        
        # Get top recommendations
        top_indices = similarities.argsort()[-top_n:][::-1]
        
        recommendations = self.data.iloc[top_indices].copy()
        recommendations['similarity_score'] = similarities[top_indices]
        
        return recommendations[['name', 'cuisine', 'price_range', 'location', 'rating', 
                               'vegetarian_friendly', 'outdoor_seating', 'similarity_score']]
    
    def _create_user_vector(self, preferences):
        """Create a feature vector based on user preferences"""
        # Initialize vector with zeros
        vector = np.zeros(6)  # 6 features: cuisine, price, location, rating, vegetarian, outdoor
        
        # Encode categorical preferences
        if 'cuisine' in preferences and 'cuisine' in self.label_encoders:
            try:
                cuisine_encoded = self.label_encoders['cuisine'].transform([preferences['cuisine']])[0]
                vector[0] = self.scaler.transform([[cuisine_encoded, 0, 0, 0, 0, 0]])[0][0]
            except ValueError:
                vector[0] = 0  # Unknown cuisine
        
        if 'price_range' in preferences and 'price_range' in self.label_encoders:
            try:
                price_encoded = self.label_encoders['price_range'].transform([preferences['price_range']])[0]
                vector[1] = self.scaler.transform([[0, price_encoded, 0, 0, 0, 0]])[0][1]
            except ValueError:
                vector[1] = 0  # Unknown price range
        
        if 'location' in preferences and 'location' in self.label_encoders:
            try:
                location_encoded = self.label_encoders['location'].transform([preferences['location']])[0]
                vector[2] = self.scaler.transform([[0, 0, location_encoded, 0, 0, 0]])[0][2]
            except ValueError:
                vector[2] = 0  # Unknown location
        
        # Handle numerical and boolean preferences
        if 'min_rating' in preferences:
            vector[3] = self.scaler.transform([[0, 0, 0, preferences['min_rating'], 0, 0]])[0][3]
        
        if 'vegetarian_friendly' in preferences:
            vector[4] = self.scaler.transform([[0, 0, 0, 0, int(preferences['vegetarian_friendly']), 0]])[0][4]
        
        if 'outdoor_seating' in preferences:
            vector[5] = self.scaler.transform([[0, 0, 0, 0, 0, int(preferences['outdoor_seating'])]])[0][5]
        
        return vector
    
    def _get_restaurant_features(self):
        """Get feature matrix for all restaurants"""
        feature_columns = ['cuisine_encoded', 'price_range_encoded', 'location_encoded', 
                          'rating', 'vegetarian_friendly', 'outdoor_seating']
        
        available_features = [col for col in feature_columns if col in self.processed_data.columns]
        return self.processed_data[available_features].values
    
    def get_restaurant_details(self, restaurant_id):
        """Get detailed information about a specific restaurant"""
        restaurant = self.data[self.data['restaurant_id'] == restaurant_id]
        if not restaurant.empty:
            return restaurant.iloc[0].to_dict()
        return None
    
    def display_data_info(self):
        """Display information about the dataset"""
        print("\n=== Dataset Information ===")
        print(f"Total restaurants: {len(self.data)}")
        print(f"\nCuisine distribution:")
        print(self.data['cuisine'].value_counts())
        print(f"\nPrice range distribution:")
        print(self.data['price_range'].value_counts())
        print(f"\nAverage rating: {self.data['rating'].mean():.2f}")
        print(f"Rating range: {self.data['rating'].min():.1f} - {self.data['rating'].max():.1f}")
