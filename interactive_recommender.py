from restaurant_recommender import RestaurantRecommendationSystem

def get_user_preferences():
    """Get user preferences through interactive input"""
    print("\nWelcome to the Restaurant Recommendation System!")
    print("Please provide your preferences (press Enter to skip any option):")
    print("-" * 50)
    
    preferences = {}
    
    # Cuisine preference
    print("\nAvailable cuisines: Italian, Chinese, Indian, Mexican, American, Japanese, Thai, French, Mediterranean, Korean")
    cuisine = input("Preferred cuisine: ").strip()
    if cuisine:
        preferences['cuisine'] = cuisine
    
    # Price range preference
    print("\nPrice ranges:")
    print("1. $ (Under $25) - Budget-friendly")
    print("2. $$ ($25-$50) - Moderate pricing")
    print("3. $$$ ($50-$100) - Upscale dining")
    print("4. $$$$ ($100+) - Fine dining")
    price_choice = input("Select price range (1-4) or enter custom: ").strip()
    
    price_mapping = {
        '1': '$ (Under $25)',
        '2': '$$ ($25-$50)',
        '3': '$$$ ($50-$100)',
        '4': '$$$$ ($100+)'
    }
    
    if price_choice in price_mapping:
        preferences['price_range'] = price_mapping[price_choice]
    elif price_choice:
        preferences['price_range'] = price_choice
    
    # Location preference
    print("\nAvailable locations: Downtown, Uptown, Midtown, Suburbs, Waterfront")
    location = input("Preferred location: ").strip()
    if location:
        preferences['location'] = location
    
    # Rating preference
    rating = input("Minimum rating (1.0-5.0): ").strip()
    if rating:
        try:
            preferences['min_rating'] = float(rating)
        except ValueError:
            print("Invalid rating, skipping...")
    
    # Vegetarian preference
    vegetarian = input("Vegetarian friendly? (yes/no): ").strip().lower()
    if vegetarian in ['yes', 'y', 'true', '1']:
        preferences['vegetarian_friendly'] = True
    elif vegetarian in ['no', 'n', 'false', '0']:
        preferences['vegetarian_friendly'] = False
    
    # Outdoor seating preference
    outdoor = input("Outdoor seating? (yes/no): ").strip().lower()
    if outdoor in ['yes', 'y', 'true', '1']:
        preferences['outdoor_seating'] = True
    elif outdoor in ['no', 'n', 'false', '0']:
        preferences['outdoor_seating'] = False
    
    return preferences

def display_recommendations(recommendations):
    """Display recommendations in a user-friendly format"""
    print("\nYour Personalized Restaurant Recommendations:")
    print("=" * 60)
    
    for idx, (_, restaurant) in enumerate(recommendations.iterrows(), 1):
        print(f"\n{idx}. {restaurant['name']}")
        print(f"   Cuisine: {restaurant['cuisine']}")
        print(f"   Price: {restaurant['price_range']}")
        print(f"   Location: {restaurant['location']}")
        print(f"   Rating: {restaurant['rating']}/5.0")
        print(f"   Vegetarian: {'Yes' if restaurant['vegetarian_friendly'] else 'No'}")
        print(f"   Outdoor Seating: {'Yes' if restaurant['outdoor_seating'] else 'No'}")
        print(f"   Match Score: {restaurant['similarity_score']:.3f}")

def main():
    """Main interactive function"""
    try:
        # Initialize the recommendation system
        print("Initializing Restaurant Recommendation System...")
        recommender = RestaurantRecommendationSystem()
        
        # Load and preprocess data
        recommender.load_data()
        recommender.preprocess_data()
        recommender.build_similarity_matrix()
        
        while True:
            # Get user preferences
            preferences = get_user_preferences()
            
            if not preferences:
                print("\nNo preferences provided. Here are some random restaurants:")
                # Show random restaurants
                random_restaurants = recommender.data.sample(5)
                for idx, (_, restaurant) in enumerate(random_restaurants.iterrows(), 1):
                    print(f"{idx}. {restaurant['name']} - {restaurant['cuisine']} ({restaurant['price_range']})")
            else:
                print(f"\nYour preferences: {preferences}")
                
                # Get recommendations
                recommendations = recommender.get_recommendations(preferences, top_n=5)
                
                # Display recommendations
                display_recommendations(recommendations)
            
            # Ask if user wants to continue
            print("\n" + "=" * 60)
            continue_choice = input("\nWould you like to get more recommendations? (yes/no): ").strip().lower()
            if continue_choice not in ['yes', 'y', 'true', '1']:
                break
        
        print("\nThank you for using the Restaurant Recommendation System!")
        print("Enjoy your dining experience!")
        
    except KeyboardInterrupt:
        print("\n\nGoodbye!")
    except Exception as e:
        print(f"\nAn error occurred: {e}")
        print("Please try again or contact support.")

if __name__ == "__main__":
    main()
