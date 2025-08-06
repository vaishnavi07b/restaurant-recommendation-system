from restaurant_recommender import RestaurantRecommendationSystem
import pandas as pd

def main():
    """Main demo function to showcase the restaurant recommendation system"""
    print("Restaurant Recommendation System Demo")
    print("=" * 50)
    
    # Initialize the recommendation system
    recommender = RestaurantRecommendationSystem()
    
    # Load and preprocess data
    print("\n1. Loading sample restaurant data...")
    data = recommender.load_data()
    
    # Display dataset information
    recommender.display_data_info()
    
    print("\n2. Preprocessing data...")
    processed_data = recommender.preprocess_data()
    
    print("\n3. Building similarity matrix...")
    similarity_matrix = recommender.build_similarity_matrix()
    
    # Test different user preference scenarios
    test_scenarios = [
        {
            'name': 'Italian Food Lover',
            'preferences': {
                'cuisine': 'Italian',
                'price_range': '$$ ($25-$50)',
                'min_rating': 4.0,
                'vegetarian_friendly': False
            }
        },
        {
            'name': 'Budget-Conscious Vegetarian',
            'preferences': {
                'cuisine': 'Indian',
                'price_range': '$ (Under $25)',
                'min_rating': 3.5,
                'vegetarian_friendly': True,
                'location': 'Downtown'
            }
        },
        {
            'name': 'Fine Dining Enthusiast',
            'preferences': {
                'price_range': '$$$$ ($100+)',
                'min_rating': 4.5,
                'outdoor_seating': True,
                'location': 'Waterfront'
            }
        },
        {
            'name': 'Asian Cuisine Explorer',
            'preferences': {
                'cuisine': 'Japanese',
                'price_range': '$$$ ($50-$100)',
                'min_rating': 4.0,
                'location': 'Midtown'
            }
        }
    ]
    
    print("\n4. Testing recommendation system with different user preferences...")
    print("=" * 60)
    
    for i, scenario in enumerate(test_scenarios, 1):
        print(f"\nScenario {i}: {scenario['name']}")
        print(f"Preferences: {scenario['preferences']}")
        print("-" * 40)
        
        recommendations = recommender.get_recommendations(
            scenario['preferences'], 
            top_n=5
        )
        
        print("Top 5 Recommendations:")
        for idx, (_, restaurant) in enumerate(recommendations.iterrows(), 1):
            print(f"{idx}. {restaurant['name']}")
            print(f"   Cuisine: {restaurant['cuisine']} | Price: {restaurant['price_range']} | Rating: {restaurant['rating']}")
            print(f"   Location: {restaurant['location']} | Similarity: {restaurant['similarity_score']:.3f}")
            print(f"   Vegetarian: {'Yes' if restaurant['vegetarian_friendly'] else 'No'} | Outdoor: {'Yes' if restaurant['outdoor_seating'] else 'No'}")
            print()
    
    # Evaluate recommendation quality
    print("\n5. Evaluating recommendation quality...")
    evaluate_recommendations(recommender, test_scenarios)

def evaluate_recommendations(recommender, test_scenarios):
    """Evaluate the quality of recommendations"""
    print("\nRecommendation Quality Evaluation")
    print("-" * 40)
    
    total_scenarios = len(test_scenarios)
    quality_scores = []
    
    for scenario in test_scenarios:
        recommendations = recommender.get_recommendations(scenario['preferences'], top_n=5)
        
        # Calculate quality metrics
        quality_score = calculate_quality_score(scenario['preferences'], recommendations)
        quality_scores.append(quality_score)
        
        print(f"Scenario: {scenario['name']}")
        print(f"Quality Score: {quality_score:.2f}/5.0")
        print(f"Average Similarity: {recommendations['similarity_score'].mean():.3f}")
        print()
    
    overall_quality = sum(quality_scores) / len(quality_scores)
    print(f"Overall System Quality: {overall_quality:.2f}/5.0")
    
    # Additional metrics
    print("\nAdditional Metrics:")
    print(f"Average recommendation similarity: {sum([recommender.get_recommendations(s['preferences'])['similarity_score'].mean() for s in test_scenarios]) / len(test_scenarios):.3f}")
    print(f"Recommendation diversity: {calculate_diversity_score(recommender, test_scenarios):.3f}")

def calculate_quality_score(preferences, recommendations):
    """Calculate a quality score for recommendations based on preference matching"""
    score = 0
    max_score = 0
    
    for _, restaurant in recommendations.iterrows():
        restaurant_score = 0
        preference_count = 0
        
        # Check cuisine match
        if 'cuisine' in preferences:
            preference_count += 1
            if restaurant['cuisine'] == preferences['cuisine']:
                restaurant_score += 1
        
        # Check price range match
        if 'price_range' in preferences:
            preference_count += 1
            if restaurant['price_range'] == preferences['price_range']:
                restaurant_score += 1
        
        # Check location match
        if 'location' in preferences:
            preference_count += 1
            if restaurant['location'] == preferences['location']:
                restaurant_score += 1
        
        # Check rating requirement
        if 'min_rating' in preferences:
            preference_count += 1
            if restaurant['rating'] >= preferences['min_rating']:
                restaurant_score += 1
        
        # Check vegetarian requirement
        if 'vegetarian_friendly' in preferences:
            preference_count += 1
            if restaurant['vegetarian_friendly'] == preferences['vegetarian_friendly']:
                restaurant_score += 1
        
        # Check outdoor seating requirement
        if 'outdoor_seating' in preferences:
            preference_count += 1
            if restaurant['outdoor_seating'] == preferences['outdoor_seating']:
                restaurant_score += 1
        
        if preference_count > 0:
            score += (restaurant_score / preference_count)
            max_score += 1
    
    return (score / max_score) * 5 if max_score > 0 else 0

def calculate_diversity_score(recommender, test_scenarios):
    """Calculate diversity score of recommendations"""
    all_cuisines = set()
    all_recommendations = []
    
    for scenario in test_scenarios:
        recommendations = recommender.get_recommendations(scenario['preferences'], top_n=5)
        all_recommendations.extend(recommendations['cuisine'].tolist())
        all_cuisines.update(recommendations['cuisine'].tolist())
    
    # Diversity is the ratio of unique cuisines to total recommendations
    return len(all_cuisines) / len(all_recommendations) if all_recommendations else 0

if __name__ == "__main__":
    main()
