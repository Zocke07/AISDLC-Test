# DCB System Architecture Guide

## System Overview

DCB (Digital Content Business) is a digital content business system designed with a microservices architecture, consisting of multiple backend services and frontend applications.

## Component Architecture

### 1. Backend Services

#### dcbp-ap
- **Tech Stack**: Spring Boot 2.5.12, Java 8
- **Main Functions**: Core business logic processing
- **Database**: PostgreSQL
- **Security**: Spring Security
- **Features**: 
  - Uses older version of Spring Boot
  - Supports Java 8
  - Contains complete business logic layer

#### dcbp-iportal
- **Tech Stack**: Spring Boot 3.2.11, Java 17
- **Main Functions**: Portal website management
- **Database**: PostgreSQL
- **Security**: Spring Security
- **Features**:
  - Uses latest version of Spring Boot
  - Supports Java 17
  - Integrates DataTables functionality
  - Modern portal architecture

### 2. Frontend Applications

#### dcbp-web2
- **Tech Stack**: Next.js 13.5.8, React 18.2.0, TypeScript
- **Main Functions**: Main frontend application
- **Features**:
  - Uses TypeScript for type safety
  - Integrates Redux Toolkit for state management
  - Uses Tailwind CSS for styling
  - Supports multi-environment deployment

#### dcbp-web-xeno
- **Tech Stack**: Spring Boot, Java, Maven
- **Main Functions**: Special business logic processing
- **Features**: Hybrid architecture, serves as both backend service and frontend application

#### dcbp-web-netflix
- **Tech Stack**: Next.js 14.2.14, React 18.3.1
- **Main Functions**: Netflix-related business frontend
- **Features**: Frontend application focused on specific business domain

#### dcbp-web-max
- **Tech Stack**: Next.js 14.2.14, React 18.3.1
- **Main Functions**: MAX-related business frontend
- **Features**: Uses the same tech stack as Netflix application

#### dcbp-web-disneyplus
- **Tech Stack**: Next.js 14.2.14, React 18.3.1
- **Main Functions**: Disney+-related business frontend
- **Features**: Maintains consistency with other streaming service frontends

### 3. Documentation & Configuration

#### dcb-doc
- **Content**: System documentation, API documentation, deployment guides
- **Purpose**: Development and maintenance reference

## Technical Features

### Backend Technologies
- **Java Spring Boot**: Main backend framework
- **PostgreSQL**: Primary database
- **Spring Security**: Security authentication
- **Spring Data JPA**: Data access layer
- **Thymeleaf**: Template engine

### Frontend Technologies
- **React**: Main frontend framework
- **Next.js**: React full-stack framework
- **TypeScript**: Type-safe JavaScript
- **Tailwind CSS**: Utility-first CSS framework
- **Redux Toolkit**: State management

### Deployment Technologies
- **Docker**: Containerized deployment
- **Maven**: Java project management
- **npm/yarn**: Node.js package management

## System Architecture Features

1. **Microservices Architecture**: Backend services are independently deployed for easy scaling and maintenance
2. **Frontend-Backend Separation**: Frontend applications are completely separated from backend services
3. **Unified Tech Stack**: Frontend applications use consistent technology stack
4. **Containerized Deployment**: All services support Docker deployment
5. **Multi-Environment Support**: Supports development, testing, production, and other environments

## Dependencies

- All frontend applications depend on backend API services
- dcbp-ap and dcbp-iportal share the database
- Frontend applications are relatively independent and can be deployed and maintained separately

## Development Recommendations

1. **Version Management**: Recommend unifying Spring Boot and React versions
2. **API Design**: Establish unified API design specifications
3. **Database Design**: Backend services need coordinated database design
4. **Deployment Strategy**: Recommend adopting CI/CD automated deployment
5. **Monitoring & Logging**: Establish unified monitoring and logging system
