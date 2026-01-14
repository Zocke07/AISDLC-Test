# DCB Project Directory Guide

## 📁 Project Overview

**DCB (Digital Content Business)** is a multi-repository project directory used to centrally manage various components of the digital content business system. This directory itself is not a git repository, but serves as a workspace to coordinate multiple independent git repositories.

## 🏗️ Directory Structure

```
DCB/
├── dcbp-ap/                 # Backend Core Service (Git Repo)
├── dcbp-iportal/            # Portal Service (Git Repo)
├── dcbp-web2/               # Main Frontend Application (Git Repo)
├── dcbp-web-xeno/           # Hybrid Web Application (Git Repo)
├── dcbp-web-netflix/        # Netflix Business Frontend (Git Repo)
├── dcbp-web-max/            # MAX Business Frontend (Git Repo)
├── dcbp-web-disneyplus/     # Disney+ Business Frontend (Git Repo)
├── dcb-doc/                 # System Documentation (Empty Directory)
└── [Various Architecture Docs]  # Project Architecture Documentation
```

## 🔧 Git Repository Management

### Each Subdirectory is an Independent Git Repository
- **dcbp-ap**: `master` branch, Spring Boot 2.5.12 + Java 8
- **dcbp-iportal**: `master` branch, Spring Boot 3.2.11 + Java 17
- **dcbp-web2**: `main` branch, Next.js 13.5.8 + React 18.2.0
- **dcbp-web-netflix**: `main` branch, Next.js 14.2.14 + React 18.3.1
- **dcbp-web-max**: `main` branch, Next.js 14.2.14 + React 18.3.1
- **dcbp-web-disneyplus**: `main` branch, Next.js 14.2.14 + React 18.3.1
- **dcbp-web-xeno**: `master` branch, Spring Boot + Java

### Git Operation Notes
- Each subdirectory requires separate git operations
- Unified git management at the DCB root directory is not possible
- Recommend using Cursor's multi-workspace feature for management

## 🎯 Cursor Operation Logic

### 1. Cross-Repository Code Analysis
- **Advantage**: Analyze all related code within a single workspace
- **Purpose**: Understand system architecture, dependencies, API design
- **Method**: Use Cursor's global search and symbol lookup features

### 2. Architecture Documentation Management
- **Location**: DCB root directory
- **Content**: System architecture diagrams, component relationships, tech stack descriptions
- **Format**: Markdown + Mermaid diagrams

### 3. Development Workflow
```
1. View overall architecture at DCB root directory
2. Enter specific subdirectory for development
3. Use Cursor's cross-directory search feature
4. Update architecture documentation at root directory
```

## 📊 System Architecture Characteristics

### Microservices Architecture
- **Backend Services**: 2 Spring Boot services, independently deployed
- **Frontend Applications**: 5 Next.js applications, unified tech stack
- **Database**: PostgreSQL, shared between services

### Unified Tech Stack
- **Frontend**: React + Next.js + Tailwind CSS
- **Backend**: Spring Boot + Java + PostgreSQL
- **Deployment**: Docker containerization

## 🚀 Recommended Cursor Workflow

### 1. Project Initialization
```bash
# Open DCB directory as workspace in Cursor
# Ensure all subdirectory git repositories are correctly cloned
```

### 2. Daily Development
```bash
# View overall architecture
# Read architecture documentation at root directory

# Enter specific service for development
cd dcbp-ap          # Backend development
cd dcbp-web2        # Frontend development

# Use Cursor's global search
# Search for specific APIs, functions, or classes
```

### 3. Architecture Maintenance
```bash
# Update architecture documentation at root directory
# Use Mermaid diagrams to update component relationships
# Record tech stack changes
```

## 📝 Documentation Maintenance Guide

### Documents Requiring Regular Updates
1. **Architecture Diagrams**: When component relationships change
2. **Tech Stack**: When versions are upgraded
3. **Dependencies**: When APIs change
4. **Deployment Guide**: When deployment processes change

### Documentation Format Standards
- Use English
- Include Mermaid diagrams
- Clear directory structure
- Version information records

## ⚠️ Important Notes

### 1. Git Operations
- Do not execute git commands at the DCB root directory
- Each subdirectory is an independent git repository
- Commits must be made in the corresponding subdirectory

### 2. Dependency Management
- Frontend applications depend on backend API services
- Backend services may share databases
- Version upgrades require coordination across multiple services

### 3. Development Environment
- Each service may have different environment requirements
- Recommend using Docker to unify development environments
- Note Java version differences (Java 8 vs Java 17)

## 🔍 Commonly Used Cursor Features

### 1. Global Search
- Search for specific functions or classes
- Cross-directory symbol lookup
- Dependency analysis

### 2. Multi-Workspace
- Open multiple related directories simultaneously
- Quick switching between different services
- Parallel development of multiple components

### 3. Architecture Visualization
- Use Mermaid diagrams
- Component relationship diagrams
- Dependency flow diagrams

## 📚 Related Documentation

- `dcb-mermaid-component-diagram.md`: Component Architecture Diagram
- `dcb-mermaid-simple.md`: Simplified Architecture Diagram
- `DCB-Architecture-Guide.md`: Detailed Architecture Guide
- `dcb-component-diagram.puml`: PlantUML Format Diagram

---

**Last Updated**: 2024
**Maintainer**: Development Team
**Purpose**: Cursor workspace management and cross-repository development
