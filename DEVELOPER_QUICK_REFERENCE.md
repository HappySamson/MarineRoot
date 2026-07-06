# Seagrass Homepage - Developer Quick Reference

## File Structure
```
seagrass/
├── templates/homepage/
│   └── homepage.html                 # Main homepage template
├── static/homepage/
│   ├── css/
│   │   ├── style.css                # Main styles (enhanced)
│   │   ├── seagrass-bg.css          # Marine theme backgrounds (NEW)
│   │   └── bootstrap.min.css
│   ├── js/
│   │   └── main.js                  # Interactive scripts (enhanced)
│   ├── img/                         # Image assets
│   ├── lib/                         # Library files
│   └── scss/                        # SCSS sources
├── DESIGN_DOCUMENTATION.md          # Detailed design docs (NEW)
└── HOMEPAGE_ENHANCEMENT_SUMMARY.md  # Implementation summary (NEW)
```

## Module Color Reference

Quick lookup for module colors and their meanings:

```css
--aqua-primary: #06b6d4;   /* AquaForge - Water/Data */
--bio-primary: #10b981;    /* BioMonitor - Plants/Life */
--stress-primary: #f59e0b; /* StressEval - Testing */
--eco-primary: #8b5cf6;    /* EcoReport - Environment */
--admin-primary: #ef4444;  /* Admin - Security */
```

## CSS Classes & Utilities

### Module Cards
```html
<!-- Module card structure -->
<a href="/module-url/" class="module-card module-aquaforge h-100">
    <div class="module-icon"><i class="bi bi-water"></i></div>
    <div class="module-content">
        <h3>Module Name</h3>
        <p class="module-subtitle">Subtitle</p>
        <p>Description</p>
        <div class="module-features">
            <span class="badge">Feature 1</span>
            <span class="badge">Feature 2</span>
        </div>
    </div>
    <div class="module-footer">
        <span class="btn-link">Access Module <i class="bi bi-arrow-right"></i></span>
    </div>
</a>
```

### Module Classes
```css
.module-aquaforge  /* Cyan theme */
.module-stresseval /* Amber theme */
.module-biomonitor /* Emerald theme */
.module-ecoreport  /* Violet theme */
.module-admin      /* Red theme */
```

### Feature Boxes
```html
<div class="feature-box">
    <div class="feature-icon"><i class="bi bi-icon"></i></div>
    <h5>Feature Title</h5>
    <p>Feature description</p>
</div>
```

## JavaScript Enhancements

### Available Functions
```javascript
// Automatic module card interactions
// - Hover effects
// - Click ripple animations
// - Staggered animations

// Scroll-triggered animations
// - Feature box animations on view
// - Auto-detection and animation
```

### Customization
To add new interactions, modify `main.js`:
```javascript
// Module card custom handler
$('.module-card').on('mouseenter', function () {
    $(this).addClass('active');
});

// Feature box scroll animation
$(window).scroll(function () {
    $('.feature-box').each(function () {
        if ($(this).offset().top <= $(window).scrollTop() + $(window).height() - 100) {
            $(this).addClass('animated fadeInUp');
        }
    });
});
```

## Hero Section Customization

### Background Gradient
Located in `seagrass-bg.css`:
```css
.hero-header {
    background: linear-gradient(135deg, rgba(240, 249, 255, 0.85) 0%, rgba(224, 242, 254, 0.85) 100%),
                radial-gradient(circle at 20% 80%, rgba(6, 182, 212, 0.08) 0%, transparent 50%),
                radial-gradient(circle at 80% 20%, rgba(16, 185, 129, 0.06) 0%, transparent 50%);
}
```

### Seagrass Animation
SVG pattern animation with swaying effect:
```css
.hero-header::before {
    animation: sway 8s ease-in-out infinite;
}

@keyframes sway {
    0%, 100% { transform: translateX(0px); }
    50% { transform: translateX(15px); }
}
```

## Responsive Breakpoints

```css
/* Mobile */
@media (max-width: 576px) {
    .module-card { font-size: smaller; }
}

/* Tablet */
@media (min-width: 576px) and (max-width: 992px) {
    .row { grid-cols: 2; }
}

/* Desktop */
@media (min-width: 992px) {
    .row { grid-cols: 5; }
}
```

## Animation Classes

### Built-in Animations
```css
.fadeInUp     /* Fade in from bottom */
.zoomIn       /* Zoom from center */
.animated     /* Base animation class */
```

### Timing
```css
/* Animation delays */
[data-wow-delay="0.1s"]
[data-wow-delay="0.2s"]
/* etc... */
```

## Adding New Modules

To add a new module to the homepage:

1. **Update HTML** - Add new card in `templates/homepage/homepage.html`:
```html
<div class="col-lg-4 col-md-6 wow fadeInUp" data-wow-delay="0.7s">
    <a href="/new-module/" class="module-card module-newmodule h-100">
        <div class="module-icon"><i class="bi bi-icon"></i></div>
        <!-- ... rest of card ... -->
    </a>
</div>
```

2. **Add CSS Theme** in `static/homepage/css/style.css`:
```css
.module-newmodule {
    border-color: #YOUR_COLOR;
}

.module-newmodule:hover {
    background: linear-gradient(135deg, rgba(YOUR_COLOR, 0.02) 0%, rgba(YOUR_COLOR, 0.05) 100%);
}

.module-newmodule .module-icon {
    color: #YOUR_COLOR;
}
```

3. **Choose Icon** - Use Bootstrap Icons: `<i class="bi bi-icon-name"></i>`

## Typography System

```css
/* Headings */
h1 { font-size: 2.75rem; font-weight: 800; }
h3 { font-size: 1.5rem; font-weight: 700; }

/* Body Text */
p { font-size: 0.95rem; line-height: 1.6; }
.lead { font-size: 1.1rem; }

/* Font Family */
font-family: 'Open Sans', 'Inter', sans-serif;
```

## Common Customizations

### Change Primary Color Theme
Edit in `seagrass-bg.css`:
```css
:root {
    --primary-color: #NEW_COLOR;
}
```

### Modify Animation Speed
Edit keyframes duration:
```css
@keyframes sway {
    animation: sway 8s ease-in-out infinite; /* Change 8s */
}
```

### Adjust Hover Effects
Edit in `style.css` - module-card hover:
```css
.module-card:hover {
    transform: translateY(-12px); /* Change distance */
    box-shadow: 0 20px 40px rgba(0, 0, 0, 0.15); /* Change shadow */
}
```

## Troubleshooting

### Animations Not Working
- Check if WOW.js is loaded: `<script src="lib/wow/wow.min.js"></script>`
- Verify CSS files are linked properly
- Check browser console for errors

### Colors Not Appearing
- Clear browser cache (Ctrl+Shift+Delete)
- Verify CSS specificity (use !important if needed)
- Check that seagrass-bg.css is linked before style.css

### Mobile Layout Issues
- Test with DevTools device emulation
- Check media queries in style.css
- Ensure Bootstrap grid classes are correct

## Performance Tips

1. **Lazy Load Images** - Add `loading="lazy"` to img tags
2. **Optimize Animations** - Use transform and opacity instead of width/height
3. **Minify CSS/JS** - Use minified versions in production
4. **Use CSS Variables** - For easy theme switching
5. **GPU Acceleration** - Use `will-change: transform` for animated elements

## Browser Support

- Chrome/Edge 90+
- Firefox 88+
- Safari 14+
- Mobile browsers (iOS Safari, Chrome Mobile)

All modern browsers support:
- CSS Grid/Flexbox
- CSS Custom Properties (Variables)
- CSS Gradients
- SVG Animations
- ES6 JavaScript

---

**Last Updated**: 2024
**Version**: 1.0
**Status**: Production Ready
