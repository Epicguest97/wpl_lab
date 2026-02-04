from django.http import HttpResponse

# Book data
BOOK_DATA = {
    'title': 'The Art of Programming',
    'author': 'John Smith',
    'cover_image': 'https://images.unsplash.com/photo-1544947950-fa07a98d237f?w=400&h=600&fit=crop',
    'isbn': '978-3-16-148410-0',
    'publication_date': 'January 15, 2025',
    'pages': 456,
    'language': 'English',
    'genre': 'Technology / Computer Science',
    'edition': 'First Edition',
    'format': 'Hardcover',
    'publisher_name': 'TechBooks Publishing House',
    'publisher_address': '123 Silicon Valley Blvd, San Francisco, CA 94102',
    'publisher_email': 'contact@techbooks.com',
    'publisher_phone': '+1 (555) 123-4567',
    'publisher_website': 'www.techbooks.com',
    'reviews': [
        {'reviewer': 'Alice Johnson', 'rating': 5, 'comment': 'An excellent book for beginners and experts alike. Highly recommended!'},
        {'reviewer': 'Bob Williams', 'rating': 4, 'comment': 'Great content with practical examples. A must-read for developers.'},
        {'reviewer': 'Carol Davis', 'rating': 5, 'comment': 'Comprehensive and well-written. Changed my approach to coding.'},
        {'reviewer': 'David Brown', 'rating': 4, 'comment': 'Very informative with clear explanations. Worth every penny.'},
    ]
}

# Common CSS styles
COMMON_STYLES = '''
    * {
        margin: 0;
        padding: 0;
        box-sizing: border-box;
    }
    body {
        font-family: 'Georgia', serif;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        min-height: 100vh;
        padding: 20px;
    }
    .container {
        max-width: 900px;
        margin: 0 auto;
        background: white;
        border-radius: 15px;
        box-shadow: 0 10px 40px rgba(0,0,0,0.2);
        overflow: hidden;
    }
    .header {
        background: #2c3e50;
        color: white;
        padding: 20px 30px;
        text-align: center;
    }
    .header h1 {
        font-size: 28px;
        margin-bottom: 5px;
    }
    .header p {
        opacity: 0.8;
        font-size: 14px;
    }
    .nav-links {
        background: #34495e;
        padding: 15px;
        display: flex;
        justify-content: center;
        gap: 20px;
        flex-wrap: wrap;
    }
    .nav-links a {
        color: white;
        text-decoration: none;
        padding: 10px 25px;
        background: #667eea;
        border-radius: 25px;
        font-size: 14px;
        transition: all 0.3s;
    }
    .nav-links a:hover {
        background: #764ba2;
        transform: translateY(-2px);
    }
    .nav-links a.active {
        background: #27ae60;
    }
    .content {
        padding: 30px;
    }
    .home-btn {
        display: inline-block;
        margin-top: 20px;
        padding: 12px 30px;
        background: #e74c3c;
        color: white;
        text-decoration: none;
        border-radius: 25px;
        font-weight: bold;
        transition: all 0.3s;
    }
    .home-btn:hover {
        background: #c0392b;
        transform: translateY(-2px);
    }
    .back-section {
        text-align: center;
        padding: 20px;
        border-top: 1px solid #eee;
    }
'''


def book_home(request):
    """Home page with book cover and navigation links"""
    
    styles = COMMON_STYLES + '''
        .book-cover-section {
            display: flex;
            flex-wrap: wrap;
            gap: 30px;
            align-items: center;
        }
        .cover-image {
            flex: 1;
            min-width: 250px;
            text-align: center;
        }
        .cover-image img {
            max-width: 100%;
            height: auto;
            max-height: 400px;
            border-radius: 10px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.3);
        }
        .book-intro {
            flex: 1;
            min-width: 280px;
        }
        .book-intro h2 {
            color: #2c3e50;
            font-size: 32px;
            margin-bottom: 10px;
        }
        .book-intro .author {
            color: #7f8c8d;
            font-size: 18px;
            margin-bottom: 20px;
        }
        .book-intro p {
            color: #555;
            line-height: 1.8;
            margin-bottom: 15px;
        }
        .nav-cards {
            display: flex;
            gap: 15px;
            margin-top: 25px;
            flex-wrap: wrap;
        }
        .nav-card {
            flex: 1;
            min-width: 150px;
            padding: 20px;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            text-decoration: none;
            border-radius: 10px;
            text-align: center;
            transition: all 0.3s;
        }
        .nav-card:hover {
            transform: translateY(-5px);
            box-shadow: 0 10px 25px rgba(102, 126, 234, 0.4);
        }
        .nav-card h3 {
            font-size: 16px;
            margin-bottom: 5px;
        }
        .nav-card p {
            font-size: 12px;
            opacity: 0.8;
        }
    '''
    
    html = f'''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{BOOK_DATA['title']} - Home</title>
    <style>{styles}</style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>Book Information</h1>
            <p>Explore everything about this book</p>
        </div>
        
        <div class="nav-links">
            <a href="/book/" class="active">Home</a>
            <a href="/book/metadata/">Metadata</a>
            <a href="/book/reviews/">Reviews</a>
            <a href="/book/publisher/">Publisher Info</a>
        </div>
        
        <div class="content">
            <div class="book-cover-section">
                <div class="cover-image">
                    <img src="{BOOK_DATA['cover_image']}" alt="Book Cover">
                </div>
                <div class="book-intro">
                    <h2>{BOOK_DATA['title']}</h2>
                    <p class="author">by {BOOK_DATA['author']}</p>
                    <p>
                        Welcome to the official information page for "{BOOK_DATA['title']}". 
                        This comprehensive guide covers everything you need to know about 
                        modern programming practices and principles.
                    </p>
                    <p>
                        Use the navigation links below to explore detailed metadata, 
                        read reviews from readers, or find publisher contact information.
                    </p>
                    
                    <div class="nav-cards">
                        <a href="/book/metadata/" class="nav-card">
                            <h3>Metadata</h3>
                            <p>ISBN, Pages, Edition</p>
                        </a>
                        <a href="/book/reviews/" class="nav-card">
                            <h3>Reviews</h3>
                            <p>Reader Feedback</p>
                        </a>
                        <a href="/book/publisher/" class="nav-card">
                            <h3>Publisher</h3>
                            <p>Contact Details</p>
                        </a>
                    </div>
                </div>
            </div>
        </div>
    </div>
</body>
</html>'''
    
    return HttpResponse(html)


def book_metadata(request):
    """Metadata page with book details"""
    
    styles = COMMON_STYLES + '''
        .metadata-section h2 {
            color: #2c3e50;
            margin-bottom: 25px;
            font-size: 28px;
        }
        .metadata-table {
            width: 100%;
            border-collapse: collapse;
        }
        .metadata-table tr {
            border-bottom: 1px solid #eee;
        }
        .metadata-table tr:last-child {
            border-bottom: none;
        }
        .metadata-table th {
            text-align: left;
            padding: 15px;
            background: #f8f9fa;
            color: #2c3e50;
            width: 35%;
            font-size: 15px;
        }
        .metadata-table td {
            padding: 15px;
            color: #555;
            font-size: 15px;
        }
        .book-mini {
            display: flex;
            align-items: center;
            gap: 20px;
            margin-bottom: 25px;
            padding-bottom: 20px;
            border-bottom: 2px solid #eee;
        }
        .book-mini img {
            width: 80px;
            height: 120px;
            object-fit: cover;
            border-radius: 5px;
            box-shadow: 0 5px 15px rgba(0,0,0,0.2);
        }
        .book-mini h3 {
            color: #2c3e50;
            margin-bottom: 5px;
        }
        .book-mini p {
            color: #7f8c8d;
        }
    '''
    
    html = f'''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{BOOK_DATA['title']} - Metadata</title>
    <style>{styles}</style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>Book Metadata</h1>
            <p>Detailed information about the book</p>
        </div>
        
        <div class="nav-links">
            <a href="/book/">Home</a>
            <a href="/book/metadata/" class="active">Metadata</a>
            <a href="/book/reviews/">Reviews</a>
            <a href="/book/publisher/">Publisher Info</a>
        </div>
        
        <div class="content">
            <div class="metadata-section">
                <div class="book-mini">
                    <img src="{BOOK_DATA['cover_image']}" alt="Book Cover">
                    <div>
                        <h3>{BOOK_DATA['title']}</h3>
                        <p>by {BOOK_DATA['author']}</p>
                    </div>
                </div>
                
                <h2>Book Details</h2>
                <table class="metadata-table">
                    <tr>
                        <th>Title</th>
                        <td>{BOOK_DATA['title']}</td>
                    </tr>
                    <tr>
                        <th>Author</th>
                        <td>{BOOK_DATA['author']}</td>
                    </tr>
                    <tr>
                        <th>ISBN</th>
                        <td>{BOOK_DATA['isbn']}</td>
                    </tr>
                    <tr>
                        <th>Publication Date</th>
                        <td>{BOOK_DATA['publication_date']}</td>
                    </tr>
                    <tr>
                        <th>Number of Pages</th>
                        <td>{BOOK_DATA['pages']} pages</td>
                    </tr>
                    <tr>
                        <th>Language</th>
                        <td>{BOOK_DATA['language']}</td>
                    </tr>
                    <tr>
                        <th>Genre</th>
                        <td>{BOOK_DATA['genre']}</td>
                    </tr>
                    <tr>
                        <th>Edition</th>
                        <td>{BOOK_DATA['edition']}</td>
                    </tr>
                    <tr>
                        <th>Format</th>
                        <td>{BOOK_DATA['format']}</td>
                    </tr>
                </table>
            </div>
            
            <div class="back-section">
                <a href="/book/" class="home-btn">← Back to Home</a>
            </div>
        </div>
    </div>
</body>
</html>'''
    
    return HttpResponse(html)


def book_reviews(request):
    """Reviews page with reader feedback"""
    
    styles = COMMON_STYLES + '''
        .reviews-section h2 {
            color: #2c3e50;
            margin-bottom: 25px;
            font-size: 28px;
        }
        .review-card {
            background: #f8f9fa;
            padding: 20px;
            border-radius: 10px;
            margin-bottom: 15px;
            border-left: 4px solid #667eea;
        }
        .review-header {
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 10px;
        }
        .reviewer-name {
            font-weight: bold;
            color: #2c3e50;
            font-size: 16px;
        }
        .rating {
            color: #f39c12;
            font-size: 18px;
        }
        .review-comment {
            color: #555;
            line-height: 1.6;
            font-style: italic;
        }
        .average-rating {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 20px;
            border-radius: 10px;
            text-align: center;
            margin-bottom: 25px;
        }
        .average-rating h3 {
            font-size: 36px;
            margin-bottom: 5px;
        }
        .average-rating p {
            opacity: 0.9;
        }
    '''
    
    # Generate review cards
    reviews_html = ""
    total_rating = 0
    for review in BOOK_DATA['reviews']:
        stars = "★" * review['rating'] + "☆" * (5 - review['rating'])
        total_rating += review['rating']
        reviews_html += f'''
        <div class="review-card">
            <div class="review-header">
                <span class="reviewer-name">{review['reviewer']}</span>
                <span class="rating">{stars}</span>
            </div>
            <p class="review-comment">"{review['comment']}"</p>
        </div>
        '''
    
    avg_rating = total_rating / len(BOOK_DATA['reviews'])
    
    html = f'''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{BOOK_DATA['title']} - Reviews</title>
    <style>{styles}</style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>Book Reviews</h1>
            <p>What readers are saying</p>
        </div>
        
        <div class="nav-links">
            <a href="/book/">Home</a>
            <a href="/book/metadata/">Metadata</a>
            <a href="/book/reviews/" class="active">Reviews</a>
            <a href="/book/publisher/">Publisher Info</a>
        </div>
        
        <div class="content">
            <div class="reviews-section">
                <div class="average-rating">
                    <h3>{avg_rating:.1f} / 5.0</h3>
                    <p>Average Rating from {len(BOOK_DATA['reviews'])} Reviews</p>
                </div>
                
                <h2>Reader Reviews</h2>
                {reviews_html}
            </div>
            
            <div class="back-section">
                <a href="/book/" class="home-btn">← Back to Home</a>
            </div>
        </div>
    </div>
</body>
</html>'''
    
    return HttpResponse(html)


def book_publisher(request):
    """Publisher information page"""
    
    styles = COMMON_STYLES + '''
        .publisher-section h2 {
            color: #2c3e50;
            margin-bottom: 25px;
            font-size: 28px;
        }
        .publisher-card {
            background: linear-gradient(135deg, #2c3e50 0%, #34495e 100%);
            color: white;
            padding: 30px;
            border-radius: 15px;
            margin-bottom: 25px;
        }
        .publisher-card h3 {
            font-size: 24px;
            margin-bottom: 20px;
            padding-bottom: 15px;
            border-bottom: 1px solid rgba(255,255,255,0.2);
        }
        .contact-item {
            display: flex;
            align-items: center;
            margin-bottom: 15px;
            font-size: 15px;
        }
        .contact-item .icon {
            width: 40px;
            height: 40px;
            background: rgba(255,255,255,0.1);
            border-radius: 50%;
            display: flex;
            align-items: center;
            justify-content: center;
            margin-right: 15px;
            font-size: 18px;
        }
        .contact-item .label {
            opacity: 0.7;
            font-size: 12px;
            display: block;
        }
        .contact-item .value {
            font-size: 15px;
        }
        .about-publisher {
            background: #f8f9fa;
            padding: 25px;
            border-radius: 10px;
        }
        .about-publisher h3 {
            color: #2c3e50;
            margin-bottom: 15px;
        }
        .about-publisher p {
            color: #555;
            line-height: 1.8;
        }
    '''
    
    html = f'''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{BOOK_DATA['title']} - Publisher Info</title>
    <style>{styles}</style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>Publisher Information</h1>
            <p>Contact details and company info</p>
        </div>
        
        <div class="nav-links">
            <a href="/book/">Home</a>
            <a href="/book/metadata/">Metadata</a>
            <a href="/book/reviews/">Reviews</a>
            <a href="/book/publisher/" class="active">Publisher Info</a>
        </div>
        
        <div class="content">
            <div class="publisher-section">
                <div class="publisher-card">
                    <h3>{BOOK_DATA['publisher_name']}</h3>
                    
                    <div class="contact-item">
                        <div class="icon">📍</div>
                        <div>
                            <span class="label">Address</span>
                            <span class="value">{BOOK_DATA['publisher_address']}</span>
                        </div>
                    </div>
                    
                    <div class="contact-item">
                        <div class="icon">📧</div>
                        <div>
                            <span class="label">Email</span>
                            <span class="value">{BOOK_DATA['publisher_email']}</span>
                        </div>
                    </div>
                    
                    <div class="contact-item">
                        <div class="icon">📞</div>
                        <div>
                            <span class="label">Phone</span>
                            <span class="value">{BOOK_DATA['publisher_phone']}</span>
                        </div>
                    </div>
                    
                    <div class="contact-item">
                        <div class="icon">🌐</div>
                        <div>
                            <span class="label">Website</span>
                            <span class="value">{BOOK_DATA['publisher_website']}</span>
                        </div>
                    </div>
                </div>
                
                <div class="about-publisher">
                    <h3>About the Publisher</h3>
                    <p>
                        {BOOK_DATA['publisher_name']} is a leading publishing house specializing in 
                        technology and computer science books. With over 20 years of experience, 
                        we have published hundreds of bestselling titles that have helped millions 
                        of readers worldwide advance their technical skills.
                    </p>
                    <p style="margin-top: 15px;">
                        Our mission is to make complex technical concepts accessible to everyone 
                        through high-quality, well-researched publications written by industry experts.
                    </p>
                </div>
            </div>
            
            <div class="back-section">
                <a href="/book/" class="home-btn">← Back to Home</a>
            </div>
        </div>
    </div>
</body>
</html>'''
    
    return HttpResponse(html)
