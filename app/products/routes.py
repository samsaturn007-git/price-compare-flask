from flask import render_template, jsonify, request, current_app
from app.products import bp
import requests
from datetime import datetime, timedelta
import logging
import json
import random
import re
import urllib.parse
import base64

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def get_svg_image(text, bg_color):
    # Create a simple SVG with the product name
    svg = f'''
    <svg width="400" height="400" xmlns="http://www.w3.org/2000/svg">
        <rect width="400" height="400" fill="#{bg_color}"/>
        <text x="50%" y="50%" font-family="Arial" font-size="24" fill="white" text-anchor="middle">{text}</text>
    </svg>
    '''
    encoded_svg = base64.b64encode(svg.encode('utf-8')).decode('utf-8')
    return f"data:image/svg+xml;base64,{encoded_svg}"

def get_mock_data(query, store='Amazon'):
    base_prices = {
        'iphone': {'min': 50000, 'max': 150000},
        'samsung': {'min': 40000, 'max': 120000},
        'tv': {'min': 25000, 'max': 100000},
        'laptop': {'min': 35000, 'max': 150000},
        'headphone': {'min': 1000, 'max': 30000},
        'default': {'min': 15000, 'max': 50000}
    }
    
    # Determine product category and price range
    query_lower = query.lower()
    price_range = next(
        (v for k, v in base_prices.items() if k in query_lower),
        base_prices['default']
    )
    
    # Generate realistic variations
    variations = []
    if 'iphone' in query_lower:
        models = ['128GB', '256GB', '512GB']
        colors = ['Midnight', 'Starlight', 'Blue', 'Purple']
        for model in models:
            for color in colors:
                variations.append(f"{query} {model} {color}")
    elif 'tv' in query_lower:
        sizes = ['43"', '50"', '55"', '65"']
        features = ['Crystal 4K', 'QLED', 'Neo QLED']
        for size in sizes:
            for feature in features:
                variations.append(f"{query} {size} {feature}")
    elif 'laptop' in query_lower:
        configs = [
            '8GB RAM 256GB SSD',
            '16GB RAM 512GB SSD',
            '16GB RAM 1TB SSD'
        ]
        for config in configs:
            variations.append(f"{query} {config}")
    else:
        variations = [query] * 5  # Default variations
    
    results = []
    for i, variant in enumerate(variations[:5]):  # Limit to 5 variations
        base_price = random.randint(price_range['min'], price_range['max'])
        # Add some price variation
        price = base_price + random.randint(-5000, 5000)
        
        # Generate proper search URLs
        encoded_query = urllib.parse.quote(variant)
        if store == 'Amazon':
            url = f"https://www.amazon.in/s?k={encoded_query}"
            bg_color = "FF9900"  # Amazon orange
        else:  # Flipkart
            url = f"https://www.flipkart.com/search?q={encoded_query}"
            bg_color = "2874F0"  # Flipkart blue
        
        # Generate SVG image
        image_url = get_svg_image(variant, bg_color)
        
        results.append({
            'title': variant,
            'price': str(price),
            'image': image_url,
            'url': url,
            'store': store,
            'rating': str(round(random.uniform(3.5, 4.9), 1)),
            'reviews': str(random.randint(100, 5000))
        })
    
    return results

def get_amazon_prices(query):
    try:
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }
        url = f"https://www.amazon.in/s?k={urllib.parse.quote(query)}"
        
        logger.info(f"Attempting to fetch Amazon data for query: {query}")
        response = requests.get(url, headers=headers, timeout=5)
        
        if response.status_code != 200:
            logger.warning(f"Amazon request failed with status {response.status_code}, using mock data")
            return get_mock_data(query, 'Amazon')
        
        # Return mock data for now since direct scraping might be blocked
        return get_mock_data(query, 'Amazon')
        
    except Exception as e:
        logger.error(f"Amazon scraping error: {str(e)}")
        return get_mock_data(query, 'Amazon')

def get_flipkart_prices(query):
    try:
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }
        url = f"https://www.flipkart.com/search?q={urllib.parse.quote(query)}"
        
        logger.info(f"Attempting to fetch Flipkart data for query: {query}")
        response = requests.get(url, headers=headers, timeout=5)
        
        if response.status_code != 200:
            logger.warning(f"Flipkart request failed with status {response.status_code}, using mock data")
            return get_mock_data(query, 'Flipkart')
        
        # Return mock data for now since direct scraping might be blocked
        return get_mock_data(query, 'Flipkart')
        
    except Exception as e:
        logger.error(f"Flipkart scraping error: {str(e)}")
        return get_mock_data(query, 'Flipkart')

@bp.route('/search', methods=['GET'])
def search():
    return render_template('products/search.html')

@bp.route('/api/search', methods=['GET'])
def api_search():
    query = request.args.get('query', '')
    if not query:
        return jsonify({'error': 'Query parameter is required'}), 400

    logger.info(f"Processing search request for query: {query}")
    
    # Get prices from different stores
    amazon_results = get_amazon_prices(query)
    flipkart_results = get_flipkart_prices(query)

    # Process and combine results
    combined_results = []
    
    # Process Amazon results
    for item in amazon_results:
        try:
            combined_results.append({
                'title': item['title'],
                'price': item['price'],
                'image': item['image'],
                'url': item['url'],
                'store': 'Amazon',
                'rating': item['rating'],
                'reviews': item['reviews']
            })
        except Exception as e:
            logger.error(f"Error processing Amazon item: {str(e)}")
    
    # Add Flipkart results
    for item in flipkart_results:
        try:
            combined_results.append({
                'title': item['title'],
                'price': item['price'],
                'image': item['image'],
                'url': item['url'],
                'store': 'Flipkart',
                'rating': item['rating'],
                'reviews': item['reviews']
            })
        except Exception as e:
            logger.error(f"Error processing Flipkart item: {str(e)}")

    logger.info(f"Returning {len(combined_results)} combined results")
    return jsonify(combined_results)

@bp.route('/api/price-history', methods=['GET'])
def price_history():
    query = request.args.get('query', '')
    if not query:
        return jsonify({'error': 'Query parameter is required'}), 400

    # Get current prices from both platforms
    amazon_results = get_amazon_prices(query)
    flipkart_results = get_flipkart_prices(query)

    # Get the lowest current price from each platform
    amazon_price = float('inf')
    flipkart_price = float('inf')

    for item in amazon_results:
        try:
            price = float(item['price'])
            if price < amazon_price:
                amazon_price = price
        except (ValueError, KeyError):
            continue

    for item in flipkart_results:
        try:
            price = float(item['price'])
            if price < flipkart_price:
                flipkart_price = price
        except (ValueError, KeyError):
            continue

    # Generate dates for the last 7 days
    days = 7
    today = datetime.now()
    dates = [(today - timedelta(days=i)).strftime('%Y-%m-%d') for i in range(days)]

    # Generate realistic price variations
    def generate_price_variations(base_price, days):
        variations = []
        current_price = base_price
        for _ in range(days):
            # Add random daily variation (-2% to +2%)
            variation = random.uniform(-0.02, 0.02)
            current_price = current_price * (1 + variation)
            variations.append(int(current_price))
        return variations

    amazon_prices = generate_price_variations(amazon_price if amazon_price != float('inf') else 50000, days)
    flipkart_prices = generate_price_variations(flipkart_price if flipkart_price != float('inf') else 48000, days)
    
    return jsonify({
        'dates': dates[::-1],
        'amazon_prices': amazon_prices[::-1],
        'flipkart_prices': flipkart_prices[::-1]
    })