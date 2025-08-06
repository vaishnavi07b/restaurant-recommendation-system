import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from restaurant_recommender import RestaurantRecommendationSystem
import numpy as np

# Page configuration
try:
    st.set_page_config(
        page_title="Restaurant Recommendation System",
        page_icon="🍽️",
        layout="wide",
        initial_sidebar_state="expanded"
    )
except Exception as e:
    pass  # Handle case where config is already set

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        color: #FF6B6B;
        text-align: center;
        margin-bottom: 2rem;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.1);
    }
    
    .sub-header {
        font-size: 1.5rem;
        color: #4ECDC4;
        margin-bottom: 1rem;
    }
    
    .recommendation-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 1.5rem;
        border-radius: 15px;
        margin: 1rem 0;
        color: white;
        box-shadow: 0 8px 32px rgba(0,0,0,0.1);
    }
    
    .metric-card {
        background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
        padding: 1rem;
        border-radius: 10px;
        text-align: center;
        color: white;
        margin: 0.5rem;
    }
    
    .sidebar .sidebar-content {
        background: linear-gradient(180deg, #667eea 0%, #764ba2 100%);
    }
    
    .stSelectbox > div > div {
        background-color: #f8f9fa;
        border-radius: 10px;
    }
    
    .stSlider > div > div {
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
    }
</style>
""", unsafe_allow_html=True)

@st.cache_data
def load_recommender():
    """Load and initialize the recommendation system"""
    try:
        recommender = RestaurantRecommendationSystem()
        recommender.load_data()
        recommender.preprocess_data()
        recommender.build_similarity_matrix()
        return recommender
    except Exception as e:
        st.error(f"Error loading recommender: {str(e)}")
        return None

def create_restaurant_card(restaurant, rank):
    """Create an attractive restaurant card"""
    st.markdown(f"""
    <div class="recommendation-card">
        <h3>#{rank} {restaurant['name']}</h3>
        <div style="display: flex; justify-content: space-between; align-items: center;">
            <div>
                <p><strong>🍽️ Cuisine:</strong> {restaurant['cuisine']}</p>
                <p><strong>💰 Price:</strong> {restaurant['price_range']}</p>
                <p><strong>💱 Currency:</strong> {restaurant.get('currency', 'N/A')}</p>
                <p><strong>📍 Location:</strong> {restaurant['location']}</p>
            </div>
            <div style="text-align: right;">
                <p><strong>⭐ Rating:</strong> {restaurant['rating']}/5.0</p>
                <p><strong>🎯 Match:</strong> {restaurant['similarity_score']:.1%}</p>
                <p><strong>🥗 Vegetarian:</strong> {'✅' if restaurant['vegetarian_friendly'] else '❌'}</p>
                <p><strong>🌤️ Outdoor:</strong> {'✅' if restaurant['outdoor_seating'] else '❌'}</p>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

def create_metrics_dashboard(data):
    """Create a metrics dashboard"""
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown(f"""
        <div class="metric-card">
            <h3>{len(data)}</h3>
            <p>Total Restaurants</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        avg_rating = data['rating'].mean()
        st.markdown(f"""
        <div class="metric-card">
            <h3>{avg_rating:.1f}⭐</h3>
            <p>Average Rating</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        cuisines = data['cuisine'].nunique()
        st.markdown(f"""
        <div class="metric-card">
            <h3>{cuisines}</h3>
            <p>Cuisine Types</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col4:
        vegetarian_count = data['vegetarian_friendly'].sum()
        st.markdown(f"""
        <div class="metric-card">
            <h3>{vegetarian_count}</h3>
            <p>Vegetarian Options</p>
        </div>
        """, unsafe_allow_html=True)

def create_visualizations(data):
    """Create interactive visualizations"""
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("🍽️ Cuisine Distribution")
        cuisine_counts = data['cuisine'].value_counts()
        fig_cuisine = px.pie(
            values=cuisine_counts.values,
            names=cuisine_counts.index,
            color_discrete_sequence=px.colors.qualitative.Set3
        )
        fig_cuisine.update_traces(textposition='inside', textinfo='percent+label')
        fig_cuisine.update_layout(height=400)
        st.plotly_chart(fig_cuisine, use_container_width=True)
    
    with col2:
        st.subheader("💰 Price Range Distribution")
        price_counts = data['price_range'].value_counts()
        fig_price = px.bar(
            x=price_counts.index,
            y=price_counts.values,
            color=price_counts.values,
            color_continuous_scale='viridis'
        )
        fig_price.update_layout(
            xaxis_title="Price Range",
            yaxis_title="Number of Restaurants",
            height=400
        )
        st.plotly_chart(fig_price, use_container_width=True)
    
    # Rating distribution
    st.subheader("⭐ Rating Distribution")
    fig_rating = px.histogram(
        data,
        x='rating',
        nbins=20,
        color_discrete_sequence=['#FF6B6B']
    )
    fig_rating.update_layout(
        xaxis_title="Rating",
        yaxis_title="Number of Restaurants",
        height=300
    )
    st.plotly_chart(fig_rating, use_container_width=True)

def main():
    # Header
    st.markdown('<h1 class="main-header">🍽️ Restaurant Recommendation System</h1>', unsafe_allow_html=True)
    st.markdown('<p style="text-align: center; font-size: 1.2rem; color: #666;">Discover your perfect dining experience with AI-powered recommendations</p>', unsafe_allow_html=True)
    
    # Load the recommendation system
    with st.spinner('Loading restaurant data...'):
        recommender = load_recommender()
        
    if recommender is None:
        st.error("Failed to load the recommendation system. Please check the console for errors.")
        st.stop()
    
    # Sidebar for user preferences
    st.sidebar.markdown('<h2 style="color: #FF6B6B;">🎯 Your Preferences</h2>', unsafe_allow_html=True)
    
    # Get unique values for dropdowns
    cuisines = ['Any'] + sorted(recommender.data['cuisine'].unique().tolist())
    price_ranges = ['Any'] + sorted(recommender.data['price_range'].unique().tolist())
    locations = ['Any'] + sorted(recommender.data['location'].unique().tolist())
    
    # User input widgets
    cuisine_pref = st.sidebar.selectbox("🍽️ Preferred Cuisine", cuisines)
    price_pref = st.sidebar.selectbox("💰 Price Range", price_ranges)
    location_pref = st.sidebar.selectbox("📍 Location", locations)
    
    min_rating = st.sidebar.slider("⭐ Minimum Rating", 1.0, 5.0, 3.0, 0.1)
    
    vegetarian = st.sidebar.radio("🥗 Vegetarian Friendly", ["Any", "Yes", "No"])
    outdoor_seating = st.sidebar.radio("🌤️ Outdoor Seating", ["Any", "Yes", "No"])
    
    num_recommendations = st.sidebar.slider("📊 Number of Recommendations", 1, 10, 5)
    
    # Build preferences dictionary
    preferences = {}
    if cuisine_pref != 'Any':
        preferences['cuisine'] = cuisine_pref
    if price_pref != 'Any':
        preferences['price_range'] = price_pref
    if location_pref != 'Any':
        preferences['location'] = location_pref
    
    preferences['min_rating'] = min_rating
    
    if vegetarian != 'Any':
        preferences['vegetarian_friendly'] = vegetarian == 'Yes'
    if outdoor_seating != 'Any':
        preferences['outdoor_seating'] = outdoor_seating == 'Yes'
    
    # Main content area
    tab1, tab2, tab3 = st.tabs(["🎯 Recommendations", "📊 Analytics", "🔍 Explore Data"])
    
    with tab1:
        st.markdown('<h2 class="sub-header">Your Personalized Recommendations</h2>', unsafe_allow_html=True)
        
        if st.button("🚀 Get Recommendations", type="primary"):
            with st.spinner('Finding the perfect restaurants for you...'):
                try:
                    recommendations = recommender.get_recommendations(preferences, top_n=num_recommendations)
                    
                    if not recommendations.empty:
                        st.success(f"Found {len(recommendations)} great restaurants for you!")
                        
                        # Display recommendations
                        for idx, (_, restaurant) in enumerate(recommendations.iterrows(), 1):
                            create_restaurant_card(restaurant, idx)
                        
                        # Download recommendations
                        csv = recommendations.to_csv(index=False)
                        st.download_button(
                            label="📥 Download Recommendations",
                            data=csv,
                            file_name="restaurant_recommendations.csv",
                            mime="text/csv"
                        )
                    else:
                        st.warning("No restaurants found matching your criteria. Try adjusting your preferences.")
                        
                except Exception as e:
                    st.error(f"An error occurred: {str(e)}")
        
        # Show current preferences
        if preferences:
            st.markdown("### 📋 Current Preferences:")
            pref_cols = st.columns(len(preferences))
            for i, (key, value) in enumerate(preferences.items()):
                with pref_cols[i % len(pref_cols)]:
                    st.info(f"**{key.replace('_', ' ').title()}:** {value}")
    
    with tab2:
        st.markdown('<h2 class="sub-header">Restaurant Analytics Dashboard</h2>', unsafe_allow_html=True)
        
        # Metrics dashboard
        create_metrics_dashboard(recommender.data)
        
        # Visualizations
        create_visualizations(recommender.data)
        
        # Additional insights
        st.subheader("🔍 Quick Insights")
        col1, col2 = st.columns(2)
        
        with col1:
            top_cuisine = recommender.data['cuisine'].mode()[0]
            st.info(f"🏆 Most Popular Cuisine: **{top_cuisine}**")
            
            top_location = recommender.data['location'].mode()[0]
            st.info(f"📍 Most Popular Location: **{top_location}**")
        
        with col2:
            highest_rated = recommender.data.loc[recommender.data['rating'].idxmax()]
            st.success(f"⭐ Highest Rated: **{highest_rated['name']}** ({highest_rated['rating']}/5.0)")
            
            veg_percentage = (recommender.data['vegetarian_friendly'].sum() / len(recommender.data)) * 100
            st.info(f"🥗 Vegetarian Options: **{veg_percentage:.1f}%**")
    
    with tab3:
        st.markdown('<h2 class="sub-header">Explore Restaurant Data</h2>', unsafe_allow_html=True)
        
        # Search and filter
        search_term = st.text_input("🔍 Search restaurants by name:")
        
        # Filter data
        filtered_data = recommender.data.copy()
        if search_term:
            filtered_data = filtered_data[filtered_data['name'].str.contains(search_term, case=False, na=False)]
        
        # Display filtered data
        st.dataframe(
            filtered_data[['name', 'cuisine', 'price_range', 'location', 'rating', 'vegetarian_friendly', 'outdoor_seating']],
            use_container_width=True,
            height=400
        )
        
        # Restaurant details
        if not filtered_data.empty:
            selected_restaurant = st.selectbox(
                "Select a restaurant for details:",
                filtered_data['name'].tolist()
            )
            
            if selected_restaurant:
                restaurant_details = filtered_data[filtered_data['name'] == selected_restaurant].iloc[0]
                
                col1, col2 = st.columns(2)
                with col1:
                    st.markdown(f"""
                    **🏪 Restaurant:** {restaurant_details['name']}
                    
                    **🍽️ Cuisine:** {restaurant_details['cuisine']}
                    
                    **💰 Price Range:** {restaurant_details['price_range']}
                    
                    **📍 Location:** {restaurant_details['location']}
                    """)
                
                with col2:
                    st.markdown(f"""
                    **⭐ Rating:** {restaurant_details['rating']}/5.0
                    
                    **📝 Reviews:** {restaurant_details['review_count']}
                    
                    **🚚 Delivery Time:** {restaurant_details['delivery_time']} mins
                    
                    **🥗 Vegetarian:** {'✅' if restaurant_details['vegetarian_friendly'] else '❌'}
                    
                    **🌤️ Outdoor Seating:** {'✅' if restaurant_details['outdoor_seating'] else '❌'}
                    """)
                
                st.markdown(f"**📄 Description:** {restaurant_details['description']}")

    # Footer
    st.markdown("---")
    st.markdown(
        '<p style="text-align: center; color: #666;">Built with ❤️ using Streamlit | Restaurant Recommendation System</p>',
        unsafe_allow_html=True
    )

if __name__ == "__main__":
    main()
