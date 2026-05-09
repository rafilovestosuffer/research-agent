# Contributing to Finance Tracker

Thank you for your interest in contributing to Finance Tracker!

## Code of Conduct

By participating in this project, you agree to maintain a respectful and harassment-free environment for everyone.

## Getting Started

### Prerequisites
- Python 3.11+
- Git
- Docker (for containerized development)

### Development Setup

1. **Fork the repository**
2. **Clone your fork**
   ```bash
   git clone https://github.com/your-username/finance-tracker.git
   cd finance-tracker
   ```

3. **Create a virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # Linux/Mac
   venv\Scripts\activate     # Windows
   ```

4. **Install dependencies**
   ```bash
   pip install -r requirements-dev.txt
   ```

5. **Set up environment variables**
   ```bash
   cp .env.example .env
   ```

6. **Run the application**
   ```bash
   flask run
   ```

## Making Changes

1. Create a feature branch
   ```bash
   git checkout -b feature/your-feature-name
   ```

2. Make your changes and commit
   ```bash
   git commit -m "feat: add your feature description"
   ```

3. Push to your fork
   ```bash
   git push origin feature/your-feature-name
   ```

4. Open a Pull Request

## Pull Request Guidelines

- Follow existing code style
- Include tests for new features
- Update documentation as needed
- Keep commits atomic and well-described