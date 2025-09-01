#!/usr/bin/env python3
"""
Setup script for WellnessConnect
This script helps set up the database and configure the application.
"""

import os
import sys
import subprocess
import getpass
from pathlib import Path

def print_banner():
    """Print the application banner."""
    print("=" * 60)
    print("🌟 WellnessConnect Setup 🌟")
    print("AI-Powered Mental Health Platform")
    print("=" * 60)
    print()

def check_python_version():
    """Check if Python version is compatible."""
    if sys.version_info < (3, 8):
        print("❌ Error: Python 3.8 or higher is required.")
        print(f"Current version: {sys.version}")
        sys.exit(1)
    print("✅ Python version check passed")

def install_dependencies():
    """Install required Python packages."""
    print("📦 Installing dependencies...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ Dependencies installed successfully")
    except subprocess.CalledProcessError:
        print("❌ Error: Failed to install dependencies")
        sys.exit(1)

def create_env_file():
    """Create .env file with configuration."""
    print("\n🔧 Creating environment configuration...")
    
    env_content = []
    
    # Secret key
    import secrets
    secret_key = secrets.token_hex(32)
    env_content.append(f"SECRET_KEY={secret_key}")
    
    # Database configuration
    print("\n📊 Database Configuration:")
    db_host = input("Database host (default: localhost): ").strip() or "localhost"
    db_port = input("Database port (default: 3306): ").strip() or "3306"
    db_name = input("Database name (default: wellness_db): ").strip() or "wellness_db"
    db_user = input("Database username: ").strip()
    db_password = getpass.getpass("Database password: ").strip()
    
    database_url = f"mysql://{db_user}:{db_password}@{db_host}:{db_port}/{db_name}"
    env_content.append(f"DATABASE_URL={database_url}")
    
    # Hugging Face API key
    print("\n🤖 Hugging Face API Configuration:")
    print("You'll need to get an API key from https://huggingface.co/")
    hf_api_key = getpass.getpass("Hugging Face API key (optional for now): ").strip()
    if hf_api_key:
        env_content.append(f"HUGGING_FACE_API_KEY={hf_api_key}")
    
    # Write .env file
    with open(".env", "w") as f:
        f.write("\n".join(env_content))
    
    print("✅ Environment file created (.env)")

def update_app_config():
    """Update app.py with database configuration."""
    print("\n⚙️ Updating application configuration...")
    
    try:
        with open("app.py", "r") as f:
            content = f.read()
        
        # Read database URL from .env
        db_url = None
        with open(".env", "r") as f:
            for line in f:
                if line.startswith("DATABASE_URL="):
                    db_url = line.split("=", 1)[1].strip()
                    break
        
        if db_url:
            # Update the database URI in app.py
            import re
            pattern = r"app\.config\['SQLALCHEMY_DATABASE_URI'\] = '.*?'"
            replacement = f"app.config['SQLALCHEMY_DATABASE_URI'] = '{db_url}'"
            content = re.sub(pattern, replacement, content)
            
            with open("app.py", "w") as f:
                f.write(content)
            
            print("✅ Application configuration updated")
        else:
            print("⚠️ Warning: Could not find DATABASE_URL in .env file")
    
    except Exception as e:
        print(f"❌ Error updating app configuration: {e}")

def create_database_script():
    """Create SQL script for database setup."""
    print("\n🗄️ Creating database setup script...")
    
    sql_script = """
-- WellnessConnect Database Setup
-- Run this script in your MySQL client

CREATE DATABASE IF NOT EXISTS wellness_db;
USE wellness_db;

-- Create user (uncomment and modify as needed)
-- CREATE USER 'wellness_user'@'localhost' IDENTIFIED BY 'your_password';
-- GRANT ALL PRIVILEGES ON wellness_db.* TO 'wellness_user'@'localhost';
-- FLUSH PRIVILEGES;

-- Tables will be created automatically by Flask-SQLAlchemy
-- when you run the application for the first time.
"""
    
    with open("database_setup.sql", "w") as f:
        f.write(sql_script)
    
    print("✅ Database setup script created (database_setup.sql)")

def print_next_steps():
    """Print next steps for the user."""
    print("\n" + "=" * 60)
    print("🎉 Setup Complete!")
    print("=" * 60)
    print("\n📋 Next Steps:")
    print("1. Set up your MySQL database:")
    print("   - Run the database_setup.sql script in your MySQL client")
    print("   - Or create the database manually")
    print()
    print("2. Get your Hugging Face API key:")
    print("   - Visit https://huggingface.co/")
    print("   - Create an account and get your API key")
    print("   - Add it to the .env file")
    print()
    print("3. Run the application:")
    print("   python app.py")
    print()
    print("4. Access the application:")
    print("   Open http://localhost:5000 in your browser")
    print()
    print("📚 For more information, see README.md")
    print("=" * 60)

def main():
    """Main setup function."""
    print_banner()
    
    # Check if we're in the right directory
    if not Path("app.py").exists():
        print("❌ Error: app.py not found. Please run this script from the project root directory.")
        sys.exit(1)
    
    # Run setup steps
    check_python_version()
    install_dependencies()
    create_env_file()
    update_app_config()
    create_database_script()
    print_next_steps()

if __name__ == "__main__":
    main()
