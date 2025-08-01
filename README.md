# Django REST Framework CRUD Project

![Django REST Framework](https://img.shields.io/badge/DJANGO-REST-ff1709?style=for-the-badge&logo=django&logoColor=white&color=ff1709&labelColor=gray)
![JWT Authentication](https://img.shields.io/badge/JWT-Authentication-black?style=for-the-badge&logo=JSON%20web%20tokens)
![Swagger Documentation](https://img.shields.io/badge/Swagger-Documentation-%2385EA2D?style=for-the-badge&logo=swagger&logoColor=black)

A comprehensive CRUD API project built with Django REST Framework featuring JWT authentication, API versioning, filtering, pagination, and Swagger documentation.

## Features

- **JWT Authentication**: Secure endpoints using JSON Web Tokens
- **API Versioning**: Support for multiple API versions (v1, v2)
- **Advanced Filtering**: Django-filter backend for complex queries
- **Pagination**: Page-based pagination with configurable page size
- **Swagger Documentation**: Interactive API documentation
- **Custom Token Serializer**: Extended JWT token claims
- **Admin Interface**: Built-in Django admin for data management
- **Search Functionality**: Full-text search across resources

## Technology Stack

### Core Frameworks
- **Django** - The web framework
- **Django REST Framework** - For building RESTful APIs
- **Simple JWT** - JWT authentication implementation

### Supporting Packages
- **drf-yasg** - Swagger/OpenAPI documentation
- **django-filter** - Advanced filtering capabilities
- **Django Admin Interface** - Built-in administration panel

### Key Configurations
- JWT-based authentication as default
- URL path versioning (v1/v2)
- Page number pagination (10 items per page)
- Combined filter and search backend
- Custom token serializer for extended claims

## Installation

Follow these steps to set up the project locally:

1. **Clone the repository**:
   ```bash
   git clone https://github.com/Nishanchaudhary/crudproject.git
   cd crudproject
