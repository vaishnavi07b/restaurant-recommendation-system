# Restaurant Recommendation System

A content-based filtering restaurant recommendation system that suggests restaurants based on user preferences such as cuisine type, price range, location, and other criteria.

## Features

- **Data Preprocessing**: Handles missing values and encodes categorical variables
- **Content-Based Filtering**: Recommends restaurants similar to user preferences
- **Multiple Criteria**: Supports cuisine, price range, location, rating, vegetarian options, and outdoor seating
- **Quality Evaluation**: Includes metrics to evaluate recommendation quality
- **Sample Data**: Comes with generated sample restaurant data for testing

## Installation

1. Install required dependencies:

```bash
pip install -r requirements.txt
```

## Usage

### 🚀 Quick Start (Recommended)

**Option 1: Main Launcher (Interactive Menu)**

```bash
python main.py
```

**Option 2: Windows Users**

- Double-click `start_app.bat` or `start_app.ps1`

**Option 3: Direct Web Launch**

```bash
python run_web_app.py
```

### 🌐 Web Interface Features

The web interface automatically opens in your browser and includes:

- 🎯 Interactive recommendation interface
- 📊 Analytics dashboard with visualizations
- 🔍 Data exploration tools
- 📱 Responsive design
- 💾 Download recommendations as CSV

### 🖥️ Command Line Interface

Run the demo to see the system in action:

```bash
python demo.py
```

Run the interactive console version:

```bash
python interactive_recommender.py
```

### 🔧 Using the Recommendation System

```python
from restaurant_recommender import RestaurantRecommendationSystem

# Initialize the system
recommender = RestaurantRecommendationSystem()

# Load data (uses sample data if no path provided)
recommender.load_data()

# Preprocess the data
recommender.preprocess_data()

# Build similarity matrix
recommender.build_similarity_matrix()

# Get recommendations based on user preferences
user_preferences = {
    'cuisine': 'Italian',
    'price_range': '$$ ($25-$50)',
    'min_rating': 4.0,
    'vegetarian_friendly': True,
    'location': 'Downtown'
}

recommendations = recommender.get_recommendations(user_preferences, top_n=5)
print(recommendations)
```

## System Architecture

### 1. Data Preprocessing

- **Missing Value Handling**: Fills missing numerical values with median, categorical with mode
- **Categorical Encoding**: Uses LabelEncoder for cuisine, price range, and location
- **Feature Normalization**: Standardizes numerical features using StandardScaler

### 2. Recommendation Criteria

The system considers the following criteria:

- **Cuisine Type**: Italian, Chinese, Indian, Mexican, etc.
- **Price Range**: $ (Under $25), $$ ($25-$50), $$$ ($50-$100), $$$$ ($100+)
- **Location**: Downtown, Uptown, Midtown, Suburbs, Waterfront
- **Rating**: Minimum rating requirement
- **Vegetarian Friendly**: Boolean preference
- **Outdoor Seating**: Boolean preference

### 3. Content-Based Filtering

- Uses cosine similarity to find restaurants similar to user preferences
- Creates user preference vectors based on input criteria
- Compares user vectors with restaurant feature vectors
- Returns top-N most similar restaurants

### 4. Evaluation Metrics

- **Quality Score**: Measures how well recommendations match user preferences
- **Similarity Score**: Cosine similarity between user preferences and recommendations
- **Diversity Score**: Measures variety in recommended cuisines

## Sample Data Structure

The system includes sample data with the following fields:

- `restaurant_id`: Unique identifier
- `name`: Restaurant name
- `cuisine`: Type of cuisine
- `price_range`: Price category ($ (Under $25), $$ ($25-$50), $$$ ($50-$100), $$$$ ($100+))
- `location`: Restaurant location
- `rating`: Average rating (1-5 stars)
- `review_count`: Number of reviews
- `delivery_time`: Estimated delivery time in minutes
- `vegetarian_friendly`: Boolean for vegetarian options
- `outdoor_seating`: Boolean for outdoor seating availability
- `description`: Restaurant description

## Testing Scenarios

The demo includes four test scenarios:

1. **Italian Food Lover**: Prefers Italian cuisine, moderate pricing ($25-$50)
2. **Budget-Conscious Vegetarian**: Seeks affordable vegetarian options (Under $25)
3. **Fine Dining Enthusiast**: Looks for high-end restaurants with outdoor seating ($100+)
4. **Asian Cuisine Explorer**: Interested in Japanese food in upscale locations ($50-$100)

## Performance Metrics

The system evaluates recommendations using:

- **Preference Matching**: How well recommendations align with user criteria
- **Average Similarity**: Mean cosine similarity of recommended restaurants
- **Recommendation Diversity**: Variety of cuisines in recommendations

## Future Enhancements

- Integration with real restaurant APIs (Yelp, Google Places)
- Collaborative filtering implementation
- Hybrid recommendation approach
- User feedback incorporation
- Real-time data updates
- Web interface development

## Requirements

- Python 3.7+
- pandas 2.0.3
- numpy 1.24.3
- scikit-learn 1.3.0
- streamlit 1.28.1 (for web interface)
- plotly 5.17.0 (for interactive visualizations)

## License

This project is for educational and demonstration purposes.
