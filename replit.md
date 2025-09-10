# Jerry Wier Land Surveyor Website

## Overview

This is a professional website for Jerry Wier Land Surveyor, a third-generation Arizona land surveying business serving Maricopa County since 1949. The website serves as a digital presence to showcase services, provide company background, and facilitate client contact. It's built as a static website with a focus on local SEO and professional presentation for potential clients seeking boundary surveys, land divisions, and elevation certificates.

## User Preferences

Preferred communication style: Simple, everyday language.

## System Architecture

### Frontend Architecture
- **Static HTML/CSS Website**: Simple, lightweight architecture using vanilla HTML, CSS, and minimal JavaScript
- **Multi-page Structure**: Separate pages for home (`index.html`) and blog (`blog.html`) with shared navigation
- **Mobile-First Design**: Responsive layout with hamburger menu for mobile navigation
- **CSS Custom Properties**: Centralized theming system using CSS variables for consistent branding
- **Google Fonts Integration**: External font loading for professional typography (Montserrat for headings, Open Sans for body text)

### Design System
- **Color Palette**: Professional blue primary (#0077CC), dark secondary (#222222), with orange accent (#FF6B35)
- **Typography Hierarchy**: Clear distinction between headings and body text using different font families
- **Component-Based Styling**: Reusable button styles and section layouts for consistency
- **Smooth Scrolling**: Enhanced user experience with CSS scroll-behavior

### Content Strategy
- **SEO Optimization**: Semantic HTML structure with proper meta tags and descriptions
- **Local Business Focus**: Emphasis on Arizona/Maricopa County service area
- **Professional Credibility**: Highlighting third-generation legacy and registration credentials
- **Direct Contact**: Prominent phone number and email for immediate client engagement

### Navigation Architecture
- **Single-Page Application Feel**: Home page uses anchor navigation for sections
- **Cross-Page Linking**: Blog page links back to home sections
- **Breadcrumb Navigation**: Clear user orientation on secondary pages
- **Active State Management**: Visual indication of current page/section

## External Dependencies

### Third-Party Services
- **Google Fonts API**: Typography service for Montserrat and Open Sans font families
- **Potential Analytics**: Structure ready for Google Analytics or similar tracking implementation

### Development Dependencies
- **No Build Process**: Direct HTML/CSS/JS serving without compilation
- **No JavaScript Frameworks**: Vanilla implementation for maximum performance and simplicity
- **Standard Web Technologies**: HTML5, CSS3, and basic JavaScript for interactive elements

### Hosting Considerations
- **Static Hosting Ready**: Compatible with any static hosting service (GitHub Pages, Netlify, Vercel, etc.)
- **No Backend Requirements**: Pure frontend implementation with no server-side dependencies
- **CDN Compatible**: Optimized for content delivery network distribution