# Web Development

## Overview
Web development encompasses building, deploying, and maintaining websites and web applications. It spans front-end (client-side), back-end (server-side), and full-stack development, enabling rich, interactive experiences across devices.

## Core Concepts
- **HTML/CSS**: Structure and styling; modern layout techniques (Flexbox, Grid).
- **JavaScript**: Core language, DOM manipulation, ES6+ features, async/await.
- **Front-end Frameworks**: React, Vue, Angular, Svelte.
- **Back-end Languages**: Node.js, Python (Django/Flask), Ruby (Rails), PHP (Laravel), Go, Java (Spring).
- **API Design**: REST, GraphQL, OpenAPI.
- **Responsive Design**: Mobile-first, CSS media queries, viewport meta tag.
- **Web Performance**: LCP, CLS, FCP, optimization techniques.

## Essential Tools & Technologies
- **Package Managers**: npm, yarn, pnpm.
- **Build Tools**: Webpack, Vite, Parcel, Rollup.
- **Testing**: Jest, Mocha, Cypress, Playwright.
- **Version Control**: Git, GitHub/GitLab/Bitbucket.
- **Linters/Formatters**: ESLint, Prettier.
- **CSS Preprocessors**: Sass, Less, PostCSS.
- **SSR/SSG**: Next.js, Nuxt, SvelteKit, Remix.

## Best Practices
- Write semantic HTML; use appropriate heading levels and ARIA landmarks.
- Keep CSS modular (BEM, CSS Modules, SCSS).
- Optimize images and use modern formats (WebP, AVIF).
- Implement lazy loading for images and code-splitting.
- Secure headers (CSP, HSTS), sanitize user inputs.
- Follow accessibility guidelines (WCAG 2.2).
- Use environment variables for secrets; never hardcode credentials.

## Common Patterns & Architectures
- **Component-driven development**: Reusable UI components.
- **Micro-frontends**: Independent, deployable frontend modules.
- **JAMstack**: JavaScript, APIs, Markup – CDN-driven pre-rendering.
- **Server-Side Rendering (SSR)**: Next.js, Nuxt for SEO and performance.
- **Progressive Web Apps (PWA)**: Offline support, push notifications, manifest.

## Learning Resources
- **MDN Web Docs**: Comprehensive reference for HTML, CSS, JS APIs.
- **FreeCodeCamp**: Full certification curriculum.
- **CSS-Tricks**: Deep dives into CSS techniques.
- **React Docs**: Official React learning path.
- **Vite Guide**: Modern build tool setup.

## Agent Workflow Guidelines
1. **Start with requirements**: Clarify target audience, browsers, performance goals.
2. **Set up repo structure**: Git init, README, .gitignore, package.json.
3. **Scaffold with framework**: Use `create-react-app`, `vite`, `next` init scripts.
4. **Implement component library**: Establish design tokens, theming.
5. **Write tests**: Unit tests for logic, E2E for critical flows.
6. **Performance audits**: Lighthouse CI, web-vitals measurement.
7. **Deploy**: Vercel/Netlify for previews, CI/CD pipeline integration.

## Do's and Don'ts
- ✅ Do use responsive images (`srcset`, `sizes`).
- ✅ Do separate concerns: HTML structure, CSS presentation, JS behavior.
- ❌ Don't use inline styles for layout; prefer CSS classes.
- ❌ Don't omit accessibility testing with screen readers.