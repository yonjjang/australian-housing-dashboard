from flask import Flask, render_template_string, jsonify
import json
from datetime import datetime
from statistics import mean, median
import re  # Added for regular expression usage

app = Flask(__name__)

# Property data
PROPERTIES_DATA = {
    "results": [
        {
            "address": {
                "sa1": "11101120615",
                "sal": "Belmont North",
                "state": "NSW",
                "street": "301 Pacific Highway"
            },
            "area_level": "address",
            "area_name": "301 Pacific Highway, Belmont North, NSW",
            "attributes": {
                "bathrooms": 2,
                "bedrooms": 4,
                "building_size": "nan",
                "description": "301 Pacific Highway, Belmont North delivers the dream balance of modern style and multi-functional living all wrapped up in a fresh, move-in-ready package. With standout features like a resort-style pool, teenage retreat and private decked entertaining zones, this home is designed for families who love a good mix of space, comfort and versatility.",
                "garage_spaces": 2,
                "land_size": "556.0"
            },
            "coordinates": {
                "latitude": -33.01533954,
                "longitude": 151.66960709
            },
            "gnaf_pid": "GANSW704073860",
            "listing_date": "2025-11-12",
            "price": 950000,
            "property_type": "House"
        },
        {
            "address": {
                "sa1": "11101120605",
                "sal": "Belmont North",
                "state": "NSW",
                "street": "82 Old Belmont Road"
            },
            "area_level": "address",
            "area_name": "82 Old Belmont Road, Belmont North, NSW",
            "attributes": {
                "bathrooms": 3,
                "bedrooms": 4,
                "building_size": "None",
                "description": "Crisply contemporary and flawlessly renovated, this home delivers a lifestyle that feels equal parts luxury and ease, positioned in a premium pocket edged by leafy reserve.",
                "garage_spaces": 4,
                "land_size": "940 m²"
            },
            "coordinates": {
                "latitude": -33.01774677,
                "longitude": 151.67214997
            },
            "gnaf_pid": "GANSW704072217",
            "listing_date": "2025-11-05",
            "price": 1300000,
            "property_type": "House"
        },
        {
            "address": {
                "sa1": "11101120624",
                "sal": "Belmont North",
                "state": "NSW",
                "street": "17 Dulungra Avenue"
            },
            "area_level": "address",
            "area_name": "17 Dulungra Avenue, Belmont North, NSW",
            "attributes": {
                "bathrooms": 3,
                "bedrooms": 5,
                "building_size": "None",
                "description": "This beautifully presented five-bedroom, three-bathroom home combines generous proportions, modern finishes, and a flexible design, creating the perfect haven for growing families.",
                "garage_spaces": 2,
                "land_size": "605 m²"
            },
            "coordinates": {
                "latitude": -33.01204354,
                "longitude": 151.66851581
            },
            "gnaf_pid": "GANSW715835616",
            "listing_date": "2025-10-08",
            "price": 1350000,
            "property_type": "House"
        },
        {
            "address": {
                "sa1": "11101120614",
                "sal": "Belmont North",
                "state": "NSW",
                "street": "10 Marian Place"
            },
            "area_level": "address",
            "area_name": "10 Marian Place, Belmont North, NSW",
            "attributes": {
                "bathrooms": 3,
                "bedrooms": 4,
                "building_size": "223 m²",
                "description": "This modern coastal contemporary home offers magnificent panoramic ocean views and a spacious, light filled layout.",
                "garage_spaces": 3,
                "land_size": "697 m²"
            },
            "coordinates": {
                "latitude": -33.01799601,
                "longitude": 151.67724811
            },
            "gnaf_pid": "GANSW711854742",
            "listing_date": "2025-11-13",
            "price": 15000000,
            "property_type": "House"
        },
        {
            "address": {
                "sa1": "11101120613",
                "sal": "Belmont North",
                "state": "NSW",
                "street": "75 Buttaba Avenue"
            },
            "area_level": "address",
            "area_name": "75 Buttaba Avenue, Belmont North, NSW",
            "attributes": {
                "bathrooms": 2,
                "bedrooms": 3,
                "building_size": "113.0",
                "description": "This is the one that keeps everyone happy... The one where both halves of the couple nod in agreement.",
                "garage_spaces": 6,
                "land_size": "696.0"
            },
            "coordinates": {
                "latitude": -33.02082227,
                "longitude": 151.67228953
            },
            "gnaf_pid": "GANSW704083961",
            "listing_date": "2025-10-23",
            "price": 1200000,
            "property_type": "House"
        },
        {
            "address": {
                "sa1": "11101120605",
                "sal": "Belmont North",
                "state": "NSW",
                "street": "38 Buttaba Avenue"
            },
            "area_level": "address",
            "area_name": "38 Buttaba Avenue, Belmont North, NSW",
            "attributes": {
                "bathrooms": 1,
                "bedrooms": 2,
                "building_size": "66 m²",
                "description": "Let's be straight... opportunities like this don't hang around. Subdivide, Build or Hold - A proven money maker just 5 mins from the beach.",
                "garage_spaces": 2,
                "land_size": "675 m²"
            },
            "coordinates": {
                "latitude": -33.02083507,
                "longitude": 151.67619156
            },
            "gnaf_pid": "GANSW704078796",
            "listing_date": "2025-11-14",
            "price": 900000,
            "property_type": "House"
        },
        {
            "address": {
                "sa1": "11101120634",
                "sal": "Belmont North",
                "state": "NSW",
                "street": "380-384 Pacific Highway"
            },
            "area_level": "address",
            "area_name": "380-384 Pacific Highway, Belmont North, NSW",
            "attributes": {
                "bathrooms": None,
                "bedrooms": None,
                "building_size": "1377.0",
                "description": "A rare strategic offering providing a prominent sought after northbound corner site location poised to capitalise on burgeoning local development.",
                "garage_spaces": None,
                "land_size": "1377.0"
            },
            "coordinates": {
                "latitude": -33.02305765,
                "longitude": 151.66381854
            },
            "gnaf_pid": "GANSW716483968",
            "listing_date": "2025-09-23",
            "price": 1800000,
            "property_type": "Unit"
        }
    ]
}


def calculate_market_insights():
    """Calculate key market statistics"""
    all_properties = PROPERTIES_DATA['results']
    houses = [p for p in all_properties if p['property_type'] == 'House']

    prices = [p['price'] for p in houses]
    land_sizes = []
    bedrooms = []

    for p in houses:
        attrs = p['attributes']
        if attrs.get('land_size'):
            try:
                clean_size = re.sub(r'[^\d.]', '', str(attrs['land_size']))
                if clean_size:
                    land_sizes.append(float(clean_size))
            except:
                pass
        if attrs.get('bedrooms'):
            bedrooms.append(attrs['bedrooms'])

    return {
        'avg_price': mean(prices),
        'median_price': median(prices),
        'min_price': min(prices),
        'max_price': max(prices),
        'avg_land_size': mean(land_sizes) if land_sizes else 0,
        'avg_bedrooms': mean(bedrooms) if bedrooms else 0,
        'total_listings': len(all_properties)
    }


@app.route('/')
def index():
    insights = calculate_market_insights()

    html = '''
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Belmont North Property Dashboard</title>
        <style>
            * { margin: 0; padding: 0; box-sizing: border-box; }
            body {
                font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, Cantarell, sans-serif;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                min-height: 100vh;
                padding: 20px;
            }
            .container { max-width: 1400px; margin: 0 auto; }
            header { text-align: center; color: white; margin-bottom: 40px; }
            h1 { font-size: 2.5em; margin-bottom: 10px; text-shadow: 2px 2px 4px rgba(0,0,0,0.2); }
            .subtitle { font-size: 1.1em; opacity: 0.9; }

            /* Stats Grid [Modified] */
            .stats-grid {
                display: grid;
                /* Reduced min-width to 160px for tighter layout */
                grid-template-columns: repeat(auto-fit, minmax(160px, 1fr));
                gap: 15px;
                margin-bottom: 30px;
            }
            .stat-card {
                background: white;
                border-radius: 12px;
                padding: 20px;
                box-shadow: 0 4px 6px rgba(0,0,0,0.1);
                transition: transform 0.2s;

                /* [Modified] Increased card height and internal alignment */
                min-height: 120px;
                display: flex;
                flex-direction: column;
                justify-content: center;
            }
            .stat-card:hover { transform: translateY(-5px); box-shadow: 0 8px 12px rgba(0,0,0,0.15); }
            .stat-label { color: #666; font-size: 0.9em; margin-bottom: 8px; }

            /* [Modified] Stat Value: Allow line wrapping */
            .stat-value {
                color: #667eea;
                font-size: 1.5em;
                font-weight: bold;
                word-break: break-word; /* Wrap text if long */
                line-height: 1.2;
            }

            /* Filters */
            .filters {
                background: white;
                border-radius: 12px;
                padding: 20px;
                margin-bottom: 30px;
                box-shadow: 0 4px 6px rgba(0,0,0,0.1);
            }
            .filter-row {
                display: grid;
                grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
                gap: 30px;
                align-items: start;
            }
            .filter-group label {
                display: block;
                margin-bottom: 8px;
                color: #333;
                font-weight: 500;
            }
            select {
                width: 100%;
                padding: 10px;
                border: 2px solid #e0e0e0;
                border-radius: 8px;
                font-size: 1em;
                transition: border-color 0.2s;
            }
            select:focus { outline: none; border-color: #667eea; }

            /* --- Range Slider CSS Start --- */
            .range-slider-container {
                position: relative;
                width: 100%;
                height: 50px;
            }
            .slider-track {
                width: 100%;
                height: 5px;
                background-color: #e0e0e0;
                position: absolute;
                top: 15px;
                border-radius: 5px;
            }
            .slider-track-fill {
                height: 5px;
                background-color: #667eea;
                position: absolute;
                top: 15px;
                z-index: 2;
                border-radius: 5px;
            }
            input[type="range"] {
                -webkit-appearance: none;
                width: 100%;
                position: absolute;
                top: 15px;
                margin: 0;
                pointer-events: none;
                background: transparent;
                z-index: 3;
            }
            /* Slider Thumb (Bullet point) */
            input[type="range"]::-webkit-slider-thumb {
                -webkit-appearance: none;
                height: 20px;
                width: 20px;
                border-radius: 50%;
                background: #667eea;
                cursor: pointer;
                pointer-events: auto;
                border: 2px solid white;
                box-shadow: 0 2px 4px rgba(0,0,0,0.2);
                margin-top: -8px;
            }
            input[type="range"]::-moz-range-thumb {
                height: 20px;
                width: 20px;
                border-radius: 50%;
                background: #667eea;
                cursor: pointer;
                pointer-events: auto;
                border: 2px solid white;
                box-shadow: 0 2px 4px rgba(0,0,0,0.2);
            }
            .price-display {
                display: flex;
                justify-content: space-between;
                margin-top: 10px;
                font-size: 0.9em;
                color: #666;
                font-weight: 500;
            }
            /* --- Range Slider CSS End --- */

            /* Property Cards */
            .properties-grid {
                display: grid;
                grid-template-columns: repeat(auto-fill, minmax(350px, 1fr));
                gap: 25px;
                margin-bottom: 30px;
            }
            .property-card {
                background: white;
                border-radius: 12px;
                overflow: hidden;
                box-shadow: 0 4px 6px rgba(0,0,0,0.1);
                transition: all 0.3s;
                cursor: pointer;
            }
            .property-card:hover { transform: translateY(-8px); box-shadow: 0 12px 20px rgba(0,0,0,0.15); }
            .property-header {
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                color: white;
                padding: 20px;
            }
            .property-price { font-size: 1.8em; font-weight: bold; margin-bottom: 5px; }
            .property-address { font-size: 0.95em; opacity: 0.95; }
            .property-body { padding: 20px; }
            .property-features {
                display: grid; grid-template-columns: repeat(3, 1fr); gap: 15px; margin-bottom: 15px;
            }
            .feature { text-align: center; padding: 10px; background: #f5f5f5; border-radius: 8px; }
            .feature-icon { font-size: 1.5em; margin-bottom: 5px; }
            .feature-value { font-weight: bold; color: #333; }
            .feature-label { font-size: 0.85em; color: #666; }
            .property-description {
                color: #666; line-height: 1.6; margin-bottom: 15px;
                display: -webkit-box; -webkit-line-clamp: 3; -webkit-box-orient: vertical; overflow: hidden;
            }
            .property-footer {
                display: flex; justify-content: space-between; align-items: center;
                padding-top: 15px; border-top: 1px solid #e0e0e0;
            }
            .value-badge { padding: 6px 12px; border-radius: 20px; font-size: 0.85em; font-weight: 600; }
            .excellent { background: #d4edda; color: #155724; }
            .good { background: #d1ecf1; color: #0c5460; }
            .premium { background: #fff3cd; color: #856404; }
            .listing-date { color: #999; font-size: 0.9em; }
            .no-results { text-align: center; padding: 60px 20px; background: white; border-radius: 12px; color: #666; }

            @media (max-width: 768px) {
                h1 { font-size: 1.8em; }
                .properties-grid { grid-template-columns: 1fr; }
            }
        </style>
    </head>
    <body>
        <div class="container">
            <header>
                <h1>🏠 Belmont North Property Market</h1>
                <p class="subtitle">Real-time insights into NSW's coastal property market</p>
            </header>

            <div class="stats-grid">
                <div class="stat-card">
                    <div class="stat-label">Average Price</div>
                    <div class="stat-value">${{ "{:,.0f}".format(insights.avg_price) }}</div>
                </div>
                <div class="stat-card">
                    <div class="stat-label">Median Price</div>
                    <div class="stat-value">${{ "{:,.0f}".format(insights.median_price) }}</div>
                </div>
                <div class="stat-card">
                    <div class="stat-label">Price Range</div>
                    <div class="stat-value">${{ "{:,.0f}".format(insights.min_price) }} - ${{ "{:,.0f}".format(insights.max_price) }}</div>
                </div>
                <div class="stat-card">
                    <div class="stat-label">Avg Bedrooms</div>
                    <div class="stat-value">{{ "{:.1f}".format(insights.avg_bedrooms) }}</div>
                </div>
                <div class="stat-card">
                    <div class="stat-label">Avg Land Size</div>
                    <div class="stat-value">{{ "{:.0f}".format(insights.avg_land_size) }}m²</div>
                </div>
                <div class="stat-card">
                    <div class="stat-label">Total Listings</div>
                    <div class="stat-value">{{ insights.total_listings }}</div>
                </div>
            </div>

            <div class="filters">
                <div class="filter-row">
                    <div class="filter-group">
                        <label>Bedrooms</label>
                        <select id="bedroomFilter">
                            <option value="">Any</option>
                            <option value="2">2+</option>
                            <option value="3">3+</option>
                            <option value="4">4+</option>
                            <option value="5">5+</option>
                        </select>
                    </div>

                    <div class="filter-group" style="min-width: 300px;">
                        <label>Price Range</label>
                        <div class="range-slider-container">
                            <div class="slider-track"></div>
                            <div class="slider-track-fill" id="trackFill"></div>
                            <input type="range" id="priceMin" min="0" max="10000000" value="0" step="100000">
                            <input type="range" id="priceMax" min="0" max="10000000" value="10000000" step="100000">
                        </div>
                        <div class="price-display">
                            <span id="priceMinDisplay">$0</span>
                            <span id="priceMaxDisplay">$10M+</span>
                        </div>
                    </div>

                    <div class="filter-group">
                        <label>Property Type</label>
                        <select id="typeFilter">
                            <option value="">All</option>
                            <option value="House">House</option>
                            <option value="Unit">Unit</option>
                        </select>
                    </div>

                    <div class="filter-group">
                        <label>Sort By</label>
                        <select id="sortFilter">
                            <option value="price_asc">Price: Low to High</option>
                            <option value="price_desc">Price: High to Low</option>
                            <option value="bedrooms_desc">Most Bedrooms</option>
                            <option value="land_desc">Largest Land</option>
                        </select>
                    </div>
                </div>
            </div>

            <div class="properties-grid" id="propertiesGrid"></div>
        </div>

        <script>
            const properties = {{ properties_list | tojson }};

            // Slider Elements
            const sliderMin = document.getElementById("priceMin");
            const sliderMax = document.getElementById("priceMax");
            const displayMin = document.getElementById("priceMinDisplay");
            const displayMax = document.getElementById("priceMaxDisplay");
            const trackFill = document.getElementById("trackFill");

            const MAX_VALUE = 10000000;

            function formatCurrency(val) {
                if (val >= 1000000) return '$' + (val / 1000000).toFixed(1) + 'M';
                if (val >= 1000) return '$' + (val / 1000).toFixed(0) + 'k';
                return '$' + val;
            }

            function updateSlider() {
                let minVal = parseInt(sliderMin.value);
                let maxVal = parseInt(sliderMax.value);

                // Prevent overlap
                if (minVal > maxVal - 500000) {
                    const gap = 500000;
                    if(this.id === "priceMin") {
                        sliderMin.value = maxVal - gap;
                        minVal = maxVal - gap;
                    } else {
                        sliderMax.value = minVal + gap;
                        maxVal = minVal + gap;
                    }
                }

                displayMin.textContent = formatCurrency(minVal);
                displayMax.textContent = formatCurrency(maxVal) + (maxVal === MAX_VALUE ? '+' : '');

                const percentMin = (minVal / MAX_VALUE) * 100;
                const percentMax = (maxVal / MAX_VALUE) * 100;

                trackFill.style.left = percentMin + "%";
                trackFill.style.width = (percentMax - percentMin) + "%";

                filterProperties();
            }

            sliderMin.addEventListener("input", updateSlider);
            sliderMax.addEventListener("input", updateSlider);


            function formatPrice(price) {
                if (price >= 1000000) {
                    return '$' + (price / 1000000).toFixed(2) + 'M';
                }
                return '$' + price.toLocaleString();
            }

            function calculateValueScore(property) {
                const attrs = property.attributes;
                const price = property.price;
                try {
                    const landSize = parseFloat(String(attrs.land_size || '0').replace('m²', '').replace(' ', ''));
                    if (landSize > 0) {
                        const pricePerSqm = price / landSize;
                        if (pricePerSqm < 1500) return { label: "Excellent Value", class: "excellent" };
                        if (pricePerSqm < 2000) return { label: "Good Value", class: "good" };
                        return { label: "Premium Pricing", class: "premium" };
                    }
                } catch(e) {}
                return { label: "Value TBD", class: "good" };
            }

            function formatDate(dateStr) {
                const date = new Date(dateStr);
                return date.toLocaleDateString('en-US', { month: 'short', day: 'numeric', year: 'numeric' });
            }

            function renderProperties(filteredProperties) {
                const grid = document.getElementById('propertiesGrid');

                if (filteredProperties.length === 0) {
                    grid.innerHTML = '<div class="no-results"><h2>No properties match your criteria</h2><p>Try adjusting your filters</p></div>';
                    return;
                }

                grid.innerHTML = filteredProperties.map(property => {
                    const attrs = property.attributes;
                    const valueScore = calculateValueScore(property);
                    const bedrooms = attrs.bedrooms || 'N/A';
                    const bathrooms = attrs.bathrooms || 'N/A';
                    const garages = attrs.garage_spaces || 'N/A';

                    return `
                        <div class="property-card">
                            <div class="property-header">
                                <div class="property-price">${formatPrice(property.price)}</div>
                                <div class="property-address">${property.address.street}</div>
                            </div>
                            <div class="property-body">
                                <div class="property-features">
                                    <div class="feature">
                                        <div class="feature-icon">🛏️</div>
                                        <div class="feature-value">${bedrooms}</div>
                                        <div class="feature-label">Beds</div>
                                    </div>
                                    <div class="feature">
                                        <div class="feature-icon">🚿</div>
                                        <div class="feature-value">${bathrooms}</div>
                                        <div class="feature-label">Baths</div>
                                    </div>
                                    <div class="feature">
                                        <div class="feature-icon">🚗</div>
                                        <div class="feature-value">${garages}</div>
                                        <div class="feature-label">Garage</div>
                                    </div>
                                </div>
                                <div class="property-description">${attrs.description || 'No description available'}</div>
                                <div class="property-footer">
                                    <span class="value-badge ${valueScore.class}">${valueScore.label}</span>
                                    <span class="listing-date">Listed ${formatDate(property.listing_date)}</span>
                                </div>
                            </div>
                        </div>
                    `;
                }).join('');
            }

            function filterProperties() {
                const bedroomFilter = document.getElementById('bedroomFilter').value;
                const typeFilter = document.getElementById('typeFilter').value;
                const sortFilter = document.getElementById('sortFilter').value;

                const minPrice = parseInt(sliderMin.value);
                const maxPrice = parseInt(sliderMax.value);

                let filtered = properties;

                // 1. Apply Filters
                filtered = filtered.filter(p => p.price >= minPrice && p.price <= maxPrice);

                if (bedroomFilter) {
                    filtered = filtered.filter(p => p.attributes.bedrooms >= parseInt(bedroomFilter));
                }

                if (typeFilter) {
                    filtered = filtered.filter(p => p.property_type === typeFilter);
                }

                // 2. Apply Sorting
                filtered.sort((a, b) => {
                    if (sortFilter === 'price_asc') {
                        return a.price - b.price;
                    } else if (sortFilter === 'price_desc') {
                        return b.price - a.price;
                    } else if (sortFilter === 'bedrooms_desc') {
                        const bedA = a.attributes.bedrooms || 0;
                        const bedB = b.attributes.bedrooms || 0;
                        return bedB - bedA;
                    } else if (sortFilter === 'land_desc') {
                        const getLand = (p) => {
                            try {
                                const raw = String(p.attributes.land_size || '0');
                                // [Fix: Escape backslash twice]
                                return parseFloat(raw.replace(/[^\\d.]/g, '')) || 0;
                            } catch(e) { return 0; }
                        };
                        return getLand(b) - getLand(a);
                    }
                    return 0;
                });

                renderProperties(filtered);
            }

            document.getElementById('bedroomFilter').addEventListener('change', filterProperties);
            document.getElementById('typeFilter').addEventListener('change', filterProperties);
            document.getElementById('sortFilter').addEventListener('change', filterProperties);

            updateSlider();
        </script>
    </body>
    </html>
    '''

    return render_template_string(
        html,
        insights=insights,
        properties_list=PROPERTIES_DATA['results']
    )


@app.route('/api/properties')
def api_properties():
    return jsonify(PROPERTIES_DATA)


@app.route('/api/insights')
def api_insights():
    return jsonify(calculate_market_insights())


if __name__ == '__main__':
    app.run(debug=True, port=5000)