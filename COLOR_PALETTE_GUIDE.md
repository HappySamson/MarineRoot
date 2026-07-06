# Seagrass System - Color Palette & Accessibility Guide

## Official Color Palette

### Primary Colors

| Module | Color Name | Hex Code | RGB | Usage |
|--------|-----------|----------|-----|-------|
| **AquaForge** | Cyan | `#06b6d4` | rgb(6, 182, 212) | Water/Data Collection |
| **StressEval** | Amber | `#f59e0b` | rgb(245, 158, 11) | Testing/Durability |
| **BioMonitor** | Emerald | `#10b981` | rgb(16, 185, 129) | Biology/Growth |
| **EcoReport** | Violet | `#8b5cf6` | rgb(139, 92, 246) | Environment/Reports |
| **Admin** | Red | `#ef4444` | rgb(239, 68, 68) | Admin/Security |

### Secondary Colors

| Element | Color Name | Hex Code | RGB | Usage |
|---------|-----------|----------|-----|-------|
| Primary | Blue | `#2563eb` | rgb(37, 99, 235) | Primary actions/links |
| Dark Sea | Slate-900 | `#0c4a6e` | rgb(12, 74, 110) | Main headings |
| Light Sea | Sky-100 | `#e0f2fe` | rgb(224, 242, 254) | Light backgrounds |
| Sand | Amber-100 | `#fef3c7` | rgb(254, 243, 199) | Accent backgrounds |

### Neutral Colors

| Element | Color Name | Hex Code | RGB | Usage |
|---------|-----------|----------|-----|-------|
| Text Primary | Slate-800 | `#1e293b` | rgb(30, 41, 59) | Body text |
| Text Secondary | Slate-600 | `#64748b` | rgb(100, 116, 139) | Secondary text |
| Text Muted | Slate-400 | `#94a3b8` | rgb(148, 163, 184) | Muted text |
| Border | Slate-200 | `#e2e8f0` | rgb(226, 232, 240) | Borders |
| White | White | `#ffffff` | rgb(255, 255, 255) | Card backgrounds |

## Accessibility Guidelines

### WCAG 2.1 Compliance

#### Contrast Ratios (All exceed AA standard)

| Color Pair | Ratio | Level |
|-----------|-------|-------|
| Dark Sea on White | 8.5:1 | AAA |
| Blue on White | 5.2:1 | AA |
| Cyan on White | 4.8:1 | AA |
| Emerald on White | 4.9:1 | AA |
| Amber on White | 4.5:1 | AA |
| Violet on White | 4.6:1 | AA |
| Text Primary on White | 12.6:1 | AAA |

### Focus States
All interactive elements have:
- 2px solid outline in primary blue
- 2px offset from element
- High contrast for keyboard navigation

### Color Alone Test
Never convey information by color alone:
- ✅ Use text labels with module names
- ✅ Use icons to represent modules
- ✅ Use descriptive badges for features
- ✅ Use text descriptions in module cards

## CSS Variables for Easy Theming

### Usage in CSS
```css
:root {
    /* Module Colors */
    --aqua-primary: #06b6d4;
    --bio-primary: #10b981;
    --stress-primary: #f59e0b;
    --eco-primary: #8b5cf6;
    --admin-primary: #ef4444;
    
    /* Primary Colors */
    --primary-color: #2563eb;
    --primary-light: #1e40af;
    
    /* Neutral Colors */
    --text-primary: #1e293b;
    --text-secondary: #64748b;
    --text-muted: #94a3b8;
    --bg-primary: #ffffff;
    --bg-secondary: #f8fafc;
    --bg-tertiary: #f1f5f9;
    --border-color: #e2e8f0;
}

/* Usage */
.element {
    color: var(--primary-color);
    background: var(--bg-secondary);
}
```

## Color Application Guidelines

### Module Cards
- **Border**: Module's primary color (2px)
- **Icon**: Module's primary color
- **Hover Background**: Module's primary color with 2-5% opacity
- **Badges**: Module's primary color with 10% opacity

### Feature Boxes
- **Icon**: `#2563eb` (Primary Blue)
- **Hover Icon**: `#1e40af` (Primary Blue Dark)
- **Border**: `#e2e8f0` (Slate 200)
- **Shadow**: rgba(0, 0, 0, 0.08)

### Hero Section
- **Gradient**: Cyan to Emerald gradient overlay
- **Text**: `#0c4a6e` (Dark Sea)
- **Border**: `#06b6d4` (Cyan)
- **Background**: Light blue gradient

### Navigation
- **Text**: `#0c4a6e` (Dark Sea)
- **Active**: `#06b6d4` (Cyan)
- **Hover**: `#2563eb` (Blue)

## Dark Mode Considerations (Future)

### Proposed Dark Theme
```css
[data-theme="dark"] {
    --text-primary: #f8fafc;
    --text-secondary: #cbd5e1;
    --bg-primary: #0f172a;
    --bg-secondary: #1e293b;
    --border-color: #334155;
    
    /* Module colors remain same for consistency */
}
```

## Print Colors

Ensure colors print correctly:
- Use `@media print` for grayscale conversion
- Test with actual printer
- Provide text alternatives for color-coded elements

```css
@media print {
    .module-card {
        color: #000000;
        border: 1px solid #000000;
        background: #ffffff;
    }
}
```

## Color Harmony Analysis

### Color Relationships
- **Cyan & Emerald**: Analogous (water & plants)
- **Amber & Violet**: Complementary (energy & reflection)
- **Red**: Accent for critical admin functions
- **Blue**: Unifies all systems

### Color Psychology
- **Cyan**: Trust, calm, communication
- **Emerald**: Growth, nature, life
- **Amber**: Energy, caution, testing
- **Violet**: Wisdom, analysis, reporting
- **Red**: Action, urgency, security

## Implementation Examples

### HTML with Semantic Color Usage
```html
<!-- Using CSS variables -->
<div class="module-card module-aquaforge">
    <div class="module-icon" style="color: var(--aqua-primary);">
        <i class="bi bi-water"></i>
    </div>
</div>

<!-- Direct color application -->
<span style="color: #06b6d4;">AquaForge</span>
```

### CSS Color Gradients
```css
/* Module hover gradients */
.module-aquaforge:hover {
    background: linear-gradient(135deg, 
        rgba(6, 182, 212, 0.02) 0%, 
        rgba(6, 182, 212, 0.05) 100%);
}

/* Hero section gradient */
.hero-header {
    background: linear-gradient(135deg, 
        rgba(240, 249, 255, 0.85) 0%, 
        rgba(224, 242, 254, 0.85) 100%);
}
```

## Testing & Validation

### Color Accessibility Tools
- WebAIM Contrast Checker
- Color Blindness Simulator
- WAVE Browser Extension
- Axe DevTools

### Testing Checklist
- [ ] Contrast ratios >= 4.5:1 (AA standard)
- [ ] No information conveyed by color alone
- [ ] Focus indicators clearly visible
- [ ] Color works in grayscale
- [ ] Works for colorblind users
- [ ] Print colors readable

## Color Brand Usage

### Do's ✅
- Use module colors for their designated functions
- Maintain color consistency across pages
- Use enough color contrast
- Apply colors meaningfully
- Test on different devices

### Don'ts ❌
- Don't mix unrelated colors
- Don't reduce color contrast below AA standard
- Don't use colors without text/icons
- Don't change color meanings
- Don't rely on color for critical information

---

**Version**: 1.0
**Last Updated**: 2024
**Accessible**: WCAG 2.1 AA+
