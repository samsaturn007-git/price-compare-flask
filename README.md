# Price Compare

A web application that compares electronics prices across Amazon and Flipkart in real-time. Built with Flask, this application helps users find the best deals on electronics products.

## Features

- Real-time price comparison between Amazon and Flipkart
- Price history tracking
- Clean, modern UI
- Category-based browsing
- Responsive design
- Search functionality

## Tech Stack

- Backend: Flask (Python)
- Frontend: Bootstrap 5, Chart.js
- Database: SQLAlchemy
- Authentication: Flask-Login

## Setup Instructions

1. Clone the repository:
```bash
git clone https://github.com/samsaturn007-git/price-compare-flask.git
cd price-compare-flask
```

2. Create and activate virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Initialize the database:
```bash
flask db upgrade
```

5. Run the application:
```bash
python run.py
```

The application will be available at `http://localhost:5000`

## Project Structure

```
price-compare-py/
├── app/
│   ├── __init__.py
│   ├── models.py
│   ├── auth/
│   │   ├── __init__.py
│   │   ├── forms.py
│   │   └── routes.py
│   ├── main/
│   │   ├── __init__.py
│   │   └── routes.py
│   ├── products/
│   │   ├── __init__.py
│   │   ├── forms.py
│   │   └── routes.py
│   ├── static/
│   └── templates/
├── migrations/
├── config.py
├── requirements.txt
└── run.py
```

## Contributing

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see the LICENSE file for details.
