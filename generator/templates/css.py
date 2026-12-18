"""CSS Styles for Portfolio - Enhanced Gallery Design"""

CSS_STYLES = '''
:root {
  --black: #000000;
  --white: #FFFFFF;
  --cyan: #00D4FF;
  --purple: #8B5CF6;
  --blue: #00D4FF;
  --neon-gradient: linear-gradient(135deg, #00D4FF, #8B5CF6);
  --neon-glow: 0 0 20px rgba(0, 212, 255, 0.3);
  --neon-glow-strong: 0 0 30px rgba(0, 212, 255, 0.5), 0 0 60px rgba(139, 92, 246, 0.3);
  --gray-dark: #111111;
  --gray-light: #F5F5F5;
  --text-on-black: #FFFFFF;
  --text-muted-black: rgba(255,255,255,0.6);
  --text-on-white: #000000;
  --text-muted-white: #555555;
}

* {
  margin: 0;
  padding: 0;
  box-sizing: border-box;
  border: 0;
}

html {
  scroll-behavior: smooth;
}

body {
  font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
  background: var(--black);
  color: var(--white);
  line-height: 1.6;
  -webkit-font-smoothing: antialiased;
}

a,
a:hover,
a:focus,
a:focus-visible {
  text-decoration: none;
}

.container {
  max-width: 1200px;
  margin: 0 auto;
  padding: 0 60px;
}

@media (max-width: 768px) {
  .container {
    padding: 0 16px;
  }
}

/* Full-width containers on mobile for ALL sections */
@media (max-width: 968px) {
  /* Make all containers no padding on tablet/mobile */
  .container {
    padding: 0;
    max-width: 100%;
  }

  /* Add padding only to text content, not video wrappers */
  .section-header,
  .project-content,
  .press-grid,
  .books-grid,
  .recognition-grid,
  .quote,
  .hero-content,
  .footer .container > * {
    padding-left: 16px;
    padding-right: 16px;
  }

  /* Project cards full bleed videos */
  .project-card .container {
    padding: 0;
  }

  .project-card .project-content {
    padding: 20px 16px;
  }

  /* All video wrappers full width edge to edge */
  .project-card .video-wrapper,
  .more-video-item .video-wrapper,
  .video-wrapper,
  .project-video {
    border-radius: 0;
    margin: 0;
    width: 100%;
  }

  .more-videos-inner {
    padding-left: 0;
    padding-right: 0;
    gap: 24px;
  }

  .more-video-item {
    padding: 0;
  }

  .more-video-item .video-title {
    padding: 8px 16px;
  }

  /* Hero adjustments */
  .hero {
    padding: 100px 16px;
  }

  /* Section padding on mobile */
  .section-black,
  .section-white,
  .section-dark {
    padding: 60px 0;
  }

  /* Stats row padding */
  .stats-row {
    padding: 0 16px;
  }
}

/* Even smaller screens - truly full width */
@media (max-width: 600px) {
  .section-header,
  .project-content,
  .press-grid,
  .books-grid,
  .recognition-grid,
  .quote,
  .hero-content,
  .stats-row {
    padding-left: 12px;
    padding-right: 12px;
  }

  .project-card .project-content {
    padding: 16px 12px;
  }

  .hero {
    padding: 80px 12px;
  }

  .more-video-item .video-title {
    padding: 8px 12px;
  }
}

/* ===========================================
   SCROLL-SYNCED NAVIGATION
   =========================================== */
.scroll-nav {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  z-index: 1000;
  background: rgba(0,0,0,0.95);
  backdrop-filter: blur(20px);

  transition: transform 0.3s ease;
}

.nav-inner {
  display: flex;
  align-items: center;
  justify-content: center;
  height: 70px;
  gap: 0;
}

nav a {
  position: relative;
  padding: 24px 32px;
  font-size: 13px;
  font-weight: 500;
  text-transform: uppercase;
  letter-spacing: 0.15em;
  color: rgba(255,255,255,0.4);
  text-decoration: none;
  transition: all 0.3s ease;
  cursor: pointer;
}

.scroll-nav-item:hover {
  color: rgba(255,255,255,0.8);
}

.scroll-nav-item.active {
  color: var(--white);
}

.scroll-nav-item::after {
  content: '';
  position: absolute;
  bottom: 0;
  left: 50%;
  width: 0;
  height: 2px;
  background: var(--blue);
  transform: translateX(-50%);
  transition: width 0.3s ease;
}

.scroll-nav-item.active::after {
  width: 30px;
}

@media (max-width: 968px) {
  .scroll-nav-item {
    padding: 20px 16px;
    font-size: 11px;
    letter-spacing: 0.1em;
  }
}

@media (max-width: 600px) {
  .scroll-nav-inner {
    overflow-x: auto;
    justify-content: flex-start;
  }
  .scroll-nav-item {
    padding: 20px 12px;
    white-space: nowrap;
  }
}

/* ===========================================
   SECTIONS
   =========================================== */
.section-black {
  background: var(--black);
  padding: 140px 0;
}

.section-white {
  background: var(--white);
  padding: 140px 0;
  color: var(--text-on-white);
}

.section-dark {
  background: var(--gray-dark);
  padding: 140px 0;
}

.section-compact {
  padding: 100px 0;
}

/* ===========================================
   TYPOGRAPHY
   =========================================== */
h1 {
  font-family: 'Playfair Display', Georgia, serif;
  font-size: 80px;
  font-weight: 900;
  letter-spacing: -0.03em;
  line-height: 1.0;
}

h2 {
  font-family: 'Playfair Display', Georgia, serif;
  font-size: 56px;
  font-weight: 700;
  letter-spacing: -0.02em;
  line-height: 1.1;
}

h3 {
  font-family: 'Inter', sans-serif;
  font-size: 36px;
  font-weight: 700;
  letter-spacing: -0.01em;
}

h4 {
  font-family: 'Inter', sans-serif;
  font-size: 24px;
  font-weight: 600;
}

.eyebrow {
  font-size: 13px;
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 0.2em;
  color: var(--blue);
  margin-bottom: 16px;
}

.lead {
  font-size: 24px;
  line-height: 1.5;
  font-weight: 400;
}

.quote {
  font-size: 28px;
  font-style: italic;
  line-height: 1.5;
  color: var(--text-muted-black);
  max-width: 900px;
  margin: 0 auto;
  text-align: center;
  padding: 60px 0;

}

.quote cite {
  display: block;
  margin-top: 24px;
  font-size: 14px;
  font-style: normal;
  font-weight: 600;
  color: var(--blue);
}

.footnote {
  font-size: 13px;
  color: var(--text-muted-black);
  margin-top: 16px;
  font-style: italic;
}

/* ===========================================
   HERO
   =========================================== */
.hero {
  min-height: 100vh;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  text-align: center;
  padding: 120px 60px;
  position: relative;
}

.section {
  padding: 100px 60px;
}

.section-header.white {
  color: var(--white);
}

.quote-section {
  padding: 80px 60px;
  text-align: center;
  background: #000;
}

.quote-section blockquote {
  font-family: 'Playfair Display', Georgia, serif;
  font-size: 24px;
  font-style: italic;
  color: rgba(255,255,255,0.7);
  max-width: 900px;
  margin: 0 auto;
}

.quote-section cite {
  display: block;
  margin-top: 20px;
  color: var(--blue);
  font-style: normal;
}

footer {
  padding: 100px 60px;
  text-align: center;
  background: #000;

}

footer h2 {
  font-family: 'Playfair Display', Georgia, serif;
  margin-bottom: 10px;
}

footer p {
  color: rgba(255,255,255,0.6);
  margin-bottom: 20px;
}

footer .email {
  display: block;
  color: var(--blue);
  font-size: 1.2rem;
  margin-bottom: 30px;
  text-decoration: none;
}

footer .social-links {
  display: flex;
  gap: 15px;
  justify-content: center;
  flex-wrap: wrap;
  margin-bottom: 40px;
}

footer .copyright {
  color: rgba(255,255,255,0.4);
  font-size: 0.85rem;
}

.hero-content {
  max-width: 1000px;
}

.hero h1 {
  margin-bottom: 24px;
}

.hero .subtitle {
  font-size: 28px;
  color: var(--blue);
  margin-bottom: 12px;
  font-weight: 600;
}

.hero .tagline {
  font-size: 20px;
  color: var(--text-muted-black);
  margin-bottom: 60px;
}

/* Stats Row */
.stats-row {
  display: flex;
  justify-content: center;
  gap: 80px;
  margin: 60px 0;
}

@media (max-width: 768px) {
  .stats-row {
    flex-wrap: wrap;
    gap: 40px;
  }
}

.stat-item {
  text-align: center;
}

.stat-item .value {
  font-size: 64px;
  font-weight: 900;
  color: var(--white);
  line-height: 1;
}

.stat-item .label {
  font-size: 12px;
  text-transform: uppercase;
  letter-spacing: 0.15em;
  color: var(--text-muted-black);
  margin-top: 8px;
}

/* ===========================================
   PROJECT CARDS - HERO VIDEO + VIEW MORE
   =========================================== */
.project-card {
  margin-bottom: 0;
}

.project-card-inner {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 80px;
  align-items: center;
}

.project-card-inner.reverse {
  direction: rtl;
}

.project-card-inner.reverse > * {
  direction: ltr;
}

@media (max-width: 968px) {
  .project-card-inner {
    grid-template-columns: 1fr;
    gap: 40px;
  }
  .project-card-inner.reverse {
    direction: ltr;
  }
}

.project-video {
  position: relative;
}

.video-wrapper {
  position: relative;
  padding-top: 56.25%;
  background: #111;
  border-radius: 12px;
  overflow: hidden;
  box-shadow: 0 20px 60px rgba(0,0,0,0.5);
}

.video-wrapper iframe {
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;

}

.project-content {
  padding: 20px 0;
}

.project-content .eyebrow {
  margin-bottom: 20px;
}

.project-content h2 {
  margin-bottom: 24px;
}

.project-content .description {
  font-size: 18px;
  line-height: 1.8;
  color: var(--text-muted-black);
  margin-bottom: 32px;
}

.project-content .highlight {
  display: inline-block;
  background: rgba(0,113,227,0.15);
  color: var(--blue);
  padding: 8px 16px;
  border-radius: 20px;
  font-size: 14px;
  font-weight: 600;
  margin-bottom: 24px;
}

.project-actions {
  display: flex;
  gap: 16px;
  flex-wrap: wrap;
}

/* Expandable Videos */
.more-videos {
  max-height: 0;
  overflow: hidden;
  transition: max-height 0.5s ease;
  margin-top: 0;
}

.more-videos.expanded {
  max-height: 2000px;
  margin-top: 60px;
}

.more-videos-inner {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 30px;
  padding: 40px 0;

}

@media (max-width: 968px) {
  .more-videos-inner {
    grid-template-columns: 1fr;
    gap: 40px;
  }
}

.more-video-item {
  position: relative;
}

.more-video-item .video-wrapper {
  margin-bottom: 12px;
}

.more-video-item .video-title {
  font-size: 14px;
  color: var(--text-muted-black);
}

/* ===========================================
   BUTTONS
   =========================================== */
.btn {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  padding: 12px 28px;
  font-size: 14px;
  font-weight: 500;
  text-decoration: none;
  border-radius: 50px;
  transition: all 0.3s ease;
  cursor: pointer;

}

.btn-primary {
  background: linear-gradient(135deg, #00D4FF, #8B5CF6);
  color: var(--white);
  box-shadow: 0 0 20px rgba(0, 212, 255, 0.3);
}

.btn-primary:hover {
  transform: translateY(-2px);
  box-shadow: 0 0 30px rgba(0, 212, 255, 0.5), 0 0 60px rgba(139, 92, 246, 0.3);
}

.btn-outline {
  background: transparent;
  color: var(--cyan);

}

.btn-outline:hover {

  background: rgba(0, 212, 255, 0.1);
  box-shadow: 0 0 20px rgba(0, 212, 255, 0.2);
}

.btn-text {
  background: transparent;
  color: var(--blue);
  padding: 16px 0;
}

.btn-text:hover {
  opacity: 0.8;
}

.btn-text .arrow {
  transition: transform 0.3s ease;
}

.btn-text:hover .arrow {
  transform: translateX(4px);
}

.btn-expand {
  background: transparent;
  color: var(--text-muted-black);

  font-size: 14px;
  padding: 12px 24px;
}

.btn-expand:hover {
  color: var(--white);

}

.btn-expand .icon {
  transition: transform 0.3s ease;
}

.btn-expand.expanded .icon {
  transform: rotate(180deg);
}

/* ===========================================
   SECTION HEADERS
   =========================================== */
.section-header {
  text-align: center;
  margin-bottom: 80px;
}

.section-header .eyebrow {
  margin-bottom: 20px;
}

.section-header h2 {
  margin-bottom: 24px;
}

.section-header .lead {
  max-width: 700px;
  margin: 0 auto;
  color: var(--text-muted-black);
}

.section-white .section-header .lead {
  color: var(--text-muted-white);
}

/* ===========================================
   PRESS CARDS
   =========================================== */
.press-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 2rem;
  padding: 2rem;
  max-width: 1200px;
  margin: 0 auto;
}

@media (max-width: 968px) {
  .press-grid {
    grid-template-columns: repeat(2, 1fr);
    gap: 1.5rem;
  }
}

@media (max-width: 600px) {
  .press-grid {
    grid-template-columns: 1fr;
    padding: 0 16px;
  }
}

.press-card {
  background: var(--white);
  border-radius: 16px;
  padding: 2rem;
  transition: all 0.3s ease;
  text-decoration: none;
  display: block;
  color: var(--text-on-white);
}

.press-card:hover {
  background: #fafafa;
  transform: translateY(-4px);
  box-shadow: 0 10px 40px rgba(0, 0, 0, 0.15);
}

.press-card .press-logo {
  width: 100%;
  aspect-ratio: 3/2;
  object-fit: contain;
  border-radius: 12px;
  margin-bottom: 1.5rem;
  background: #000;
  padding: 1rem;
}

.press-card .publication {
  color: #666;
  font-size: 0.85rem;
  margin-bottom: 0.5rem;
  display: block;
}

.press-card h4 {
  color: var(--text-on-white);
  font-size: 1.15rem;
  margin: 0.5rem 0;
  line-height: 1.3;
  font-weight: 600;
}

.press-card .excerpt {
  color: #666;
  font-size: 0.9rem;
  line-height: 1.5;
  margin-top: 0.75rem;
}

/* ===========================================
   RECOGNITION
   =========================================== */
.recognition-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 40px;
}

@media (max-width: 968px) {
  .recognition-grid {
    grid-template-columns: repeat(2, 1fr);
  }
}

@media (max-width: 600px) {
  .recognition-grid {
    grid-template-columns: 1fr;
  }
}

.recognition-item {
  text-align: center;
  padding: 40px 30px;
  background: rgba(255,255,255,0.03);
  border-radius: 16px;

}

.recognition-item .year {
  font-size: 13px;
  color: var(--blue);
  font-weight: 600;
  margin-bottom: 16px;
  letter-spacing: 0.1em;
}

.recognition-item h4 {
  color: var(--white);
  margin-bottom: 12px;
  font-size: 18px;
}

.recognition-item p {
  color: var(--text-muted-black);
  font-size: 14px;
  line-height: 1.6;
}

/* ===========================================
   BOOKS
   =========================================== */
.books-grid {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 40px;
}

@media (max-width: 768px) {
  .books-grid {
    grid-template-columns: 1fr;
  }
}

.book-card {
  background: var(--white);
  border-radius: 16px;
  padding: 48px;
  text-align: center;
  color: var(--text-on-white);
}

.book-card .year {
  font-size: 13px;
  color: var(--blue);
  font-weight: 600;
  margin-bottom: 20px;
  letter-spacing: 0.1em;
}

.book-card h4 {
  color: var(--text-on-white);
  margin-bottom: 12px;
  font-size: 24px;
}

.book-card .subtitle {
  color: var(--text-muted-white);
  font-size: 16px;
  margin-bottom: 20px;
}

.book-card .press {
  font-size: 13px;
  font-style: italic;
  color: var(--text-muted-white);
  margin-bottom: 24px;
}

/* ===========================================
   FOOTER
   =========================================== */
.footer {
  background: var(--black);
  padding: 100px 0;
  text-align: center;

}

.footer h3 {
  color: var(--white);
  margin-bottom: 16px;
  font-size: 32px;
}

.footer .email {
  font-size: 18px;
  color: var(--text-muted-black);
  margin-bottom: 40px;
}

.footer .social-links {
  display: flex;
  gap: 12px;
  justify-content: center;
  flex-wrap: wrap;
  margin-bottom: 60px;
}

.footer .copyright {
  font-size: 13px;
  color: rgba(255,255,255,0.4);
  max-width: 600px;
  margin: 0 auto;
}

/* ===========================================
   RESPONSIVE TYPOGRAPHY
   =========================================== */
@media (max-width: 768px) {
  h1 {
    font-size: 48px;
  }

  h2 {
    font-size: 36px;
  }

  h3 {
    font-size: 28px;
  }

  .lead {
    font-size: 18px;
  }

  .quote {
    font-size: 20px;
    padding: 40px 0;
  }

  .section-black,
  .section-white,
  .section-dark {
    padding: 100px 0;
  }

  .stat-item .value {
    font-size: 48px;
  }
}

/* ===========================================
   ANIMATIONS
   =========================================== */
@keyframes fadeInUp {
  from {
    opacity: 0;
    transform: translateY(40px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

[data-aos="fade-up"] {
  opacity: 0;
  transform: translateY(40px);
  transition: opacity 0.8s ease, transform 0.8s ease;
}

[data-aos="fade-up"].aos-animate {
  opacity: 1;
  transform: translateY(0);
}

/* ===========================================
   PRESS LOGOS SHOWCASE - "IN THE NEWS" MARQUEE
   =========================================== */
.press-showcase {
  background: linear-gradient(180deg, #000 0%, #0a0a0a 50%, #000 100%);
  padding: 12rem 0;
  width: 100%;
  overflow: hidden;
  position: relative;
  cursor: pointer;
  transition: all 0.3s ease;
}

.press-showcase::before {
  content: "";
  position: absolute;
  top: 50%;
  left: 50%;
  transform: translate(-50%, -50%);
  width: 1200px;
  height: 400px;
  background: radial-gradient(ellipse at center, rgba(0,212,255,0.08) 0%, transparent 70%);
  pointer-events: none;
}

.press-marquee-container {
  width: 100%;
  overflow: hidden;
  position: relative;
}

.press-logos-scroll {
  display: flex;
  align-items: center;
  gap: 8rem;
  animation: scroll-logos 50s linear infinite;
  will-change: transform;
}

.press-logo-item {
  flex-shrink: 0;
}

.press-logo-item img {
  height: 240px;
  width: auto;
  object-fit: contain;
  opacity: 0.7;
  filter: brightness(1.2);
  transition: all 0.3s ease;
}

.press-showcase:hover::before {
  background: radial-gradient(ellipse at center, rgba(0,212,255,0.12) 0%, transparent 70%);
}

.press-showcase:hover .press-logo-item img {
  opacity: 1;
  filter: brightness(1.4) drop-shadow(0 0 20px rgba(0,212,255,0.3));
}

@keyframes scroll-logos {
  0% {
    transform: translateX(0);
  }
  100% {
    transform: translateX(-50%);
  }
}

@media (max-width: 968px) {
  .press-showcase {
    padding: 4rem 0;
  }

  .press-logos-scroll {
    gap: 5rem;
    animation-duration: 40s;
  }

  .press-logo-item img {
    height: 180px;
  }
}

@media (max-width: 600px) {
  .press-showcase {
    padding: 6rem 0;
  }

  .press-logos-scroll {
    gap: 4rem;
    animation-duration: 30s;
  }

  .press-logo-item img {
    height: 120px;
  }
}
'''


COMPONENT_STYLES = '''
/* Hero Portrait */
.hero-portrait {
  margin-bottom: 2.5rem;
}
.hero-portrait img {
  width: 280px;
  height: 350px;
  border-radius: 16px;
  object-fit: cover;
  object-position: top center;

  box-shadow: 0 0 50px rgba(0, 212, 255, 0.25), 0 0 100px rgba(139, 92, 246, 0.15);
  transition: all 0.3s ease;
}
.hero-portrait img:hover {

  box-shadow: 0 0 70px rgba(0, 212, 255, 0.4), 0 0 120px rgba(139, 92, 246, 0.25);
  transform: scale(1.02);
}

/* Timeline Markers */
.timeline-marker {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 1rem;
  padding: 3rem 0;
  background: #000;
}
.marker-line {
  flex: 1;
  height: 1px;
  background: linear-gradient(90deg, transparent, #333, transparent);
  max-width: 200px;
}
.marker-circle {
  background: #1a1a1a;

  border-radius: 50px;
  padding: 0.75rem 1.5rem;
  color: #fff;
  font-family: 'Inter', sans-serif;
  font-weight: 600;
  font-size: 0.9rem;
}
.marker-label {
  color: #666;
  font-size: 0.8rem;
  text-transform: uppercase;
  letter-spacing: 0.1em;
}

/* Featured Nav Link - Neon Cyan */
nav a.featured {
  background: linear-gradient(135deg, #00D4FF, #8B5CF6);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
  font-weight: 600;
  text-shadow: 0 0 30px rgba(0, 212, 255, 0.5);
}
nav a.featured:hover {
  text-shadow: 0 0 40px rgba(0, 212, 255, 0.8), 0 0 60px rgba(139, 92, 246, 0.5);
}
nav a:hover {
  color: #00D4FF !important;
}

/* Mobile identity lockup */
.mobile-title {
  display: none;
}
.mobile-title-first {
  color: #FFFFFF;
}
.mobile-title-last {
  color: #FFFFFF;
}

/* Hamburger Menu Button */
.hamburger {
  display: none;
  flex-direction: column;
  justify-content: center;
  gap: 5px;
  width: 30px;
  height: 30px;
  padding: 0;

  background: transparent;
  cursor: pointer;
  z-index: 1002;
  position: relative;
}
.hamburger span {
  display: block;
  width: 100%;
  height: 2px;
  background: #fff;
  transition: all 0.3s ease;
}
.hamburger.active span:nth-child(1) {
  transform: rotate(45deg) translate(5px, 5px);
}
.hamburger.active span:nth-child(2) {
  opacity: 0;
}
.hamburger.active span:nth-child(3) {
  transform: rotate(-45deg) translate(5px, -5px);
}

/* Mobile Menu Modal */
.mobile-menu {
  display: none;
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: rgba(0, 0, 0, 0.98);
  z-index: 1001;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  gap: 20px;
  opacity: 0;
  visibility: hidden;
  transition: opacity 0.3s ease, visibility 0.3s ease;
}
.mobile-menu.active {
  opacity: 1;
  visibility: visible;
}
.mobile-menu a {
  font-size: 24px;
  font-weight: 500;
  color: rgba(255,255,255,0.8);
  text-decoration: none;
  padding: 16px 32px;
  text-transform: uppercase;
  letter-spacing: 0.15em;
  transition: all 0.3s ease;
}
.mobile-menu a:hover {
  color: #00D4FF;
}
.mobile-menu a.featured {
  background: linear-gradient(135deg, #00D4FF, #8B5CF6);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
  font-weight: 600;
}

/* Submenu - Separate Row */
.submenu-nav {
  background: rgba(10, 10, 10, 0.95);

  padding: 10px 0;
  position: sticky;
  top: 60px;
  z-index: 999;
  backdrop-filter: blur(10px);
}
.submenu-inner {
  max-width: 1200px;
  margin: 0 auto;
  display: flex;
  justify-content: center;
  align-items: center;
  gap: 2.5rem;
}
.submenu-link {
  color: rgba(255, 255, 255, 0.6);
  font-size: 0.85rem;
  font-weight: 400;
  text-transform: uppercase;
  letter-spacing: 0.1em;
  text-decoration: none;
  transition: all 0.3s ease;
  padding: 8px 12px;
}
.submenu-link:hover {
  color: #00D4FF;
}

/* Mobile Nav Responsive */
@media (max-width: 768px) {
  .scroll-nav {
    z-index: 1002;
  }
  .mobile-title {
    display: inline-flex;
    align-items: baseline;
    gap: 0.34em;
    padding: 0;
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
    font-size: clamp(1rem, 4.8vw, 1.25rem);
    font-weight: 600;
    line-height: 1;
    letter-spacing: -0.02em;
    text-transform: none;
    text-shadow: none;
  }
  .hamburger {
    display: flex;
    flex: 0 0 30px;
    margin-left: auto;
  }
  .nav-inner a:not(.mobile-title) {
    display: none;
  }
  .mobile-menu {
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    align-content: start;
    align-items: stretch;
    justify-content: stretch;
    gap: 0.65rem;
    padding: max(5.75rem, calc(env(safe-area-inset-top) + 4.25rem)) 1rem max(1.25rem, env(safe-area-inset-bottom));
    overflow-y: auto;
  }
  .mobile-menu a {
    display: flex;
    align-items: center;
    justify-content: center;
    min-height: 44px;
    padding: 0.6rem 0.5rem;

    border-radius: 999px;
    background: rgba(255, 255, 255, 0.035);
    font-size: 0.72rem;
    line-height: 1.15;
    letter-spacing: 0.1em;
    text-align: center;
  }
  .mobile-menu a.featured {

    background: linear-gradient(135deg, #00D4FF, #8B5CF6);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
  }
  .mobile-menu a:last-child {
    grid-column: 1 / -1;
  }
  .mobile-menu-close {
    display: none;
  }
  .mobile-menu-close:hover {

    color: #00D4FF;
  }
  .scroll-nav .nav-inner {
    justify-content: space-between;
    padding: 0 20px;
  }

  /* Hide submenu bar on mobile */
  .submenu-nav {
    display: none;
  }
}

/* Impact Cards */
.impact-card {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 2rem;
  background: #0a0a0a;
  padding: 2rem;
  margin-bottom: 1px;
  max-width: 1200px;
  margin-left: auto;
  margin-right: auto;
}
.impact-card:nth-child(even) {
  direction: rtl;
}
.impact-card:nth-child(even) > * {
  direction: ltr;
}
.impact-card .card-video iframe {
  width: 100%;
  aspect-ratio: 16/9;
  border-radius: 8px;
  box-shadow: 0 20px 60px rgba(0,212,255,0.15);

}
.impact-card .highlight {
  display: inline-block;
  background: linear-gradient(135deg, rgba(0,212,255,0.15), rgba(139,92,246,0.15));
  color: #00D4FF;
  padding: 0.5rem 1rem;
  border-radius: 4px;
  font-size: 0.85rem;
  font-weight: 500;
  margin-bottom: 1rem;

}
.impact-card h3 {
  font-family: 'Playfair Display', serif;
  font-size: 2rem;
  margin: 0.5rem 0;
  color: #fff;
}
.impact-card .role {
  color: #888;
  margin-bottom: 1rem;
}

/* Company Press Quotes */
.company-press-quote {
  margin-top: 1.5rem;
  padding: 1rem;
  background: rgba(0,212,255,0.05);

  border-radius: 0 8px 8px 0;
}
.company-press-quote .quote-text {
  font-family: 'Playfair Display', serif;
  font-style: italic;
  color: rgba(255,255,255,0.8);
  font-size: 0.95rem;
  line-height: 1.6;
  margin-bottom: 0.5rem;
}
.company-press-quote .quote-source {
  color: rgba(255,255,255,0.5);
  font-size: 0.8rem;
}
.company-press-quote .quote-source strong {
  color: #00D4FF;
}

/* Project Cards */
.project-card {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 2rem;
  background: #0a0a0a;
  padding: 2rem;
  margin-bottom: 1px;
  max-width: 1200px;
  margin-left: auto;
  margin-right: auto;
}
.project-card:nth-child(odd) {
  direction: rtl;
}
.project-card:nth-child(odd) > * {
  direction: ltr;
}
.project-card .card-video iframe {
  width: 100%;
  aspect-ratio: 16/9;
  border-radius: 8px;
  box-shadow: 0 20px 60px rgba(0,212,255,0.15);

}
.project-card .highlight {
  display: inline-block;
  background: linear-gradient(135deg, rgba(0,212,255,0.1), rgba(139,92,246,0.1));
  color: #00D4FF;
  padding: 0.5rem 1rem;
  border-radius: 4px;
  font-size: 0.85rem;
  margin-bottom: 1rem;

}
.project-card h3 {
  font-family: 'Playfair Display', serif;
  font-size: 1.75rem;
  margin: 0.5rem 0;
  color: #fff;
}
.project-card .quote {
  font-style: italic;
  color: #888;

  padding-left: 1rem;
  margin: 1rem 0;
}
.project-card-actions { display: flex; flex-wrap: wrap; gap: 12px; margin-top: 24px; }

.early-innovations { background: var(--ink); }
.early-innovations > summary {
  display: flex;
  align-items: center;
  justify-content: space-between;
  width: min(1224px, calc(100% - 96px));
  min-height: 88px;
  margin: 0 auto;
  color: var(--paper);
  cursor: pointer;
  font: 600 clamp(1rem, 1.4vw, 1.2rem)/1.2 var(--font-sans);
  list-style: none;
}
.early-innovations > summary::-webkit-details-marker { display: none; }
.early-innovations > summary:focus-visible { outline: 2px solid var(--lilac); outline-offset: 8px; }
.early-innovations-icon { color: var(--lilac); font-size: 1.8rem; font-weight: 300; transition: transform .25s ease; }
.early-innovations[open] .early-innovations-icon { transform: rotate(45deg); }
.early-innovations-content { padding-top: 24px; }
@media (max-width: 700px) {
  .early-innovations > summary { width: calc(100% - 48px); min-height: 72px; }
  .early-innovations-content { padding-top: 16px; }
}

/* Innovation Cards */
.innovation-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(350px, 1fr));
  gap: 1rem;
  padding: 2rem;
  max-width: 1200px;
  margin-left: auto;
  margin-right: auto;
}
.innovation-card {
  background: #0a0a0a;
  border-radius: 12px;
  overflow: hidden;
}
.innovation-card.featured {
  grid-column: 1 / -1;
  background: linear-gradient(135deg, rgba(0,212,255,0.05), rgba(139,92,246,0.08));

  padding: 2rem;
}
.innovation-card .badge {
  display: inline-block;
  background: linear-gradient(135deg, rgba(0,212,255,0.15), rgba(139,92,246,0.15));
  color: #00D4FF;
  padding: 0.5rem 1rem;
  border-radius: 4px;
  font-size: 0.85rem;
  margin-bottom: 1rem;

}
.innovation-card .year-badge {
  display: inline-block;
  background: rgba(0,212,255,0.1);
  color: #00D4FF;
  padding: 0.25rem 0.75rem;
  border-radius: 4px;
  font-size: 0.75rem;

}
.innovation-card h3 {
  font-family: 'Playfair Display', serif;
  font-size: 1.5rem;
  margin: 0.5rem 0;
  color: #fff;
}
.innovation-card .tagline {
  background: linear-gradient(135deg, #00D4FF, #8B5CF6);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
  font-weight: 500;
  margin-bottom: 0.5rem;
}
.innovation-card .card-content {
  padding: 1.5rem;
}
.innovation-card .card-video iframe {
  width: 100%;
  aspect-ratio: 16/9;
  box-shadow: 0 20px 60px rgba(0,212,255,0.15);

  border-radius: 8px;
}

/* Filmography */
.filmography .film-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(400px, 1fr));
  gap: 2rem;
  padding: 2rem;
  max-width: 1200px;
  margin-left: auto;
  margin-right: auto;
}
.film-video iframe {
  width: 100%;
  aspect-ratio: 16/9;
  border-radius: 8px;
  box-shadow: 0 20px 60px rgba(0,212,255,0.15);

}
.film-video .video-title {
  color: #888;
  text-align: center;
  margin-top: 0.5rem;
}
.film-links {
  display: flex;
  justify-content: center;
  align-items: center;
  gap: 2rem;
  padding: 2rem;
}
.ves-badge {
  background: linear-gradient(135deg, #b8860b, #daa520);
  color: #000;
  padding: 0.5rem 1rem;
  border-radius: 4px;
  font-weight: 600;
  font-size: 0.85rem;
}

/* Books */
.books-grid {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 2.5rem;
  padding: 3rem 2rem;
  max-width: 1200px;
  margin: 0 auto;
}
.book-card:last-child:nth-child(odd) {
  grid-column: 1 / -1;
  width: min(100%, calc((100% - 2.5rem) / 2));
  justify-self: center;
}
.book-card {
  background: #0a0a0a;
  border-radius: 16px;
  padding: 2.5rem;
  transition: all 0.3s ease;
}
.book-actions {
  display: flex;
  flex-wrap: wrap;
  justify-content: center;
  gap: 0.75rem;
}
.book-card:hover {
  background: #111;
  transform: translateY(-4px);
}
.book-cover-link { display: block; }
.book-cover-link:focus-visible { outline: 2px solid var(--cyan); outline-offset: 4px; }
.book-cover {
  width: 100%;
  height: auto;
  aspect-ratio: 1 / 1;
  object-fit: cover;
  border-radius: 12px;
  margin-bottom: 1.5rem;

  box-shadow: 0 0 30px rgba(0, 212, 255, 0.15), 0 10px 40px rgba(0, 0, 0, 0.3);
  transition: all 0.3s ease;
}
.book-cover--portrait {
  height: auto;
  aspect-ratio: 2 / 3;
  object-fit: contain;
  background: #050505;
}
.book-card:hover .book-cover {

  box-shadow: 0 0 50px rgba(0, 212, 255, 0.3), 0 15px 60px rgba(0, 0, 0, 0.4);
  transform: scale(1.02);
}
.book-card .year {
  color: #666;
  font-size: 0.85rem;
  margin-bottom: 0.5rem;
}
.book-card h3 {
  font-family: 'Playfair Display', serif;
  font-size: 1.25rem;
  margin: 0.5rem 0;
  color: #fff;
  line-height: 1.3;
}
.book-card .subtitle {
  color: #888;
  font-size: 0.85rem;
  margin-bottom: 1rem;
  line-height: 1.4;
}
.book-card .press {
  color: #00D4FF;
  font-size: 0.85rem;
  margin-bottom: 1rem;
}

/* Press */
.press-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
  gap: 1rem;
  padding: 2rem;
}
.press-card {
  background: #0a0a0a;
  border-radius: 8px;
  padding: 1.5rem;
  text-decoration: none;
  transition: all 0.3s ease;

}
.press-card:hover {
  background: #111;
  transform: translateY(-2px);

  box-shadow: 0 0 20px rgba(0, 212, 255, 0.1);
}
.press-card .publication {
  color: #00D4FF;
  font-size: 0.8rem;
  font-weight: 600;
  text-transform: uppercase;
}

.press-card h4 {
  color: #fff;
  font-size: 1rem;
  margin: 0.5rem 0;
}
.press-card p {
  color: #888;
  font-size: 0.85rem;
}

/* Bio/Artist Intro Section */
.bio-section {
  padding: 6rem 4rem;
  background: linear-gradient(180deg, #000 0%, #0a0a0a 100%);
}
.bio-content {
  max-width: 900px;
  margin: 0 auto;
}
.bio-headline {
  font-family: 'Playfair Display', serif;
  font-size: 2.5rem;
  color: #fff;
  margin-bottom: 1.5rem;
  text-align: center;
}
.bio-profile-image {
  margin: 0 auto 3rem;
  overflow: hidden;
  border-radius: 12px;
  box-shadow: 0 18px 48px rgba(0, 0, 0, 0.42);
}
.bio-profile-image img {
  display: block;
  width: 100%;
  height: auto;
  aspect-ratio: 16 / 9;
  object-fit: cover;
}
@media (max-width: 700px) {
  .bio-profile-image img {
    aspect-ratio: 6 / 9;
    object-position: 40% center;
  }
}
.bio-featured-article {
  max-width: 600px;
  margin: 0 auto 3rem;
  padding: 1.5rem;
  background: linear-gradient(135deg, rgba(0,212,255,0.08), rgba(139,92,246,0.08));

  border-radius: 12px;
  text-align: center;
}
.bio-featured-article a {
  text-decoration: none;
}
.bio-featured-article .article-label {
  color: #00D4FF;
  font-size: 0.8rem;
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 0.1em;
  margin-bottom: 0.5rem;
}
.bio-featured-article .article-title {
  display: block;
  color: #fff;
  font-size: 1.1rem;
  font-weight: 500;
  margin-bottom: 1.25rem;
}
.bio-featured-article .article-title:hover,
.bio-featured-article .article-title:focus-visible {
  color: #00D4FF;
  outline: none;
}
.bio-read-button {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  min-width: 116px;
  margin-bottom: 1.1rem;
  padding: 0.7rem 1.15rem;
  color: #00131a;
  background: #00D4FF;
  border-radius: 999px;
  font-size: 0.9rem;
  font-weight: 800;
  transition: background 0.2s ease, transform 0.2s ease;
}
.bio-read-button:hover,
.bio-read-button:focus-visible {
  background: #63e6ff;
  outline: none;
  transform: translateY(-2px);
}
.bio-featured-article .article-source {
  color: rgba(255,255,255,0.5);
  font-size: 0.85rem;
}
.bio-intro {
  font-size: 1.2rem;
  line-height: 1.8;
  color: rgba(255,255,255,0.8);
  margin-bottom: 3rem;
  text-align: center;
}
.eb1a-card {
  background: linear-gradient(135deg, rgba(0,212,255,0.08), rgba(139,92,246,0.08));

  border-radius: 16px;
  padding: 2.5rem;
  margin-bottom: 2rem;
}
.eb1a-card h3 {
  font-family: 'Playfair Display', serif;
  font-size: 1.5rem;
  color: #fff;
  margin-bottom: 1rem;
}
.eb1a-card .eb1a-description {
  color: rgba(255,255,255,0.7);
  margin-bottom: 1.5rem;
  line-height: 1.7;
}
.eb1a-criteria {
  list-style: none;
  padding: 0;
}
.eb1a-criteria li {
  color: rgba(255,255,255,0.8);
  padding: 0.5rem 0;
  padding-left: 2rem;
  position: relative;
  font-size: 0.95rem;
}
.eb1a-criteria li::before {
  content: "✓";
  position: absolute;
  left: 0;
  color: #00D4FF;
  font-weight: bold;
}
.eb1a-wikipedia-link {
  display: flex;
  width: fit-content;
  margin: 1.5rem auto 0;
  padding: 0.72rem 1.1rem;
  color: #00131a;
  background: #00D4FF;
  border-radius: 999px;
  font-size: 0.9rem;
  font-weight: 800;
  text-decoration: none;
  transition: background 0.2s ease, transform 0.2s ease;
}
.eb1a-wikipedia-link:hover,
.eb1a-wikipedia-link:focus-visible {
  background: #63e6ff;
  outline: none;
  transform: translateY(-2px);
}
.bio-summary {
  font-size: 1.1rem;
  line-height: 1.8;
  color: rgba(255,255,255,0.7);
  text-align: center;
  font-style: italic;
}

/* Press Quote Dividers */
.press-quote-divider {
  padding: 4rem 2rem;
  background: linear-gradient(180deg, #050505 0%, #0a0a0a 50%, #050505 100%);
  text-align: center;
}
.press-quote-divider blockquote {
  font-family: 'Playfair Display', serif;
  font-size: 1.5rem;
  font-style: italic;
  color: rgba(255,255,255,0.8);
  max-width: 800px;
  margin: 0 auto 1rem;
  line-height: 1.6;
}
.press-quote-divider .source {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 0.5rem;
}
.press-quote-divider .source-name {
  color: #00D4FF;
  font-weight: 600;
  font-size: 0.9rem;
}
.press-quote-divider .source-context {
  color: rgba(255,255,255,0.5);
  font-size: 0.85rem;
}
.press-quote-divider a {
  color: #00D4FF;
  text-decoration: none;
}
.press-quote-divider a:hover {
  text-decoration: none;
}

/* Professional Profile / PDF.js Resume Viewer */
.professional-profile {
  position: relative;
  overflow: hidden;
  padding: 6rem 4rem;
  background: linear-gradient(135deg, #071522 0%, #0c0d18 54%, #161022 100%);


}
.professional-profile::before {
  content: "";
  position: absolute;
  inset: -30% auto auto -12%;
  width: 620px;
  height: 620px;
  border-radius: 50%;
  background: radial-gradient(circle, rgba(0, 212, 255, 0.07), transparent 68%);
  pointer-events: none;
}
.professional-profile::after {
  content: "";
  position: absolute;
  right: -12%;
  bottom: -45%;
  width: 620px;
  height: 620px;
  border-radius: 50%;
  background: radial-gradient(circle, rgba(139, 92, 246, 0.07), transparent 68%);
  pointer-events: none;
}
.professional-profile-inner {
  position: relative;
  z-index: 1;
  display: grid;
  grid-template-columns: minmax(260px, 0.75fr) minmax(0, 1.25fr);
  gap: 3rem;
  max-width: 1220px;
  margin: 0 auto;
  align-items: center;
}
.professional-profile-eyebrow {
  display: block;
  color: #00D4FF;
  font-size: 0.75rem;
  font-weight: 700;
  letter-spacing: 0.15em;
  text-transform: uppercase;
}
.professional-profile-copy :is(h1, h2) {
  margin: 0.7rem 0 1.2rem;
  color: #fff;
  font-family: 'Playfair Display', serif;
  font-size: clamp(2.3rem, 4vw, 3.9rem);
  line-height: 1.08;
}
.professional-profile-copy p {
  max-width: 500px;
  color: rgba(255, 255, 255, 0.75);
  font-size: 1.08rem;
  line-height: 1.75;
}
.professional-profile-actions {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 1rem;
  margin-top: 2rem;
}
.professional-profile-download {
  display: inline-flex;
  padding: 0.9rem 1.15rem;
  border-radius: 6px;
  background: #00D4FF;
  color: #00141b;
  font-size: 0.92rem;
  font-weight: 800;
  transition: transform 0.25s ease, box-shadow 0.25s ease;
}
.professional-profile-download:hover,
.professional-profile-download:focus-visible {
  box-shadow: 0 0 28px rgba(0, 212, 255, 0.38);
  transform: translateY(-2px);
}
.professional-profile-open {
  color: rgba(255, 255, 255, 0.8);
  font-size: 0.9rem;
  font-weight: 600;
}
.professional-profile-open:hover,
.professional-profile-open:focus-visible {
  color: #00D4FF;
}
.professional-profile-viewer {
  overflow: hidden;
  background: rgba(0, 0, 0, 0.38);

  border-radius: 12px;
  box-shadow: 0 28px 80px rgba(0, 0, 0, 0.42), 0 0 45px rgba(0, 212, 255, 0.1);
}
.professional-profile-toolbar {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 1rem;
  min-height: 52px;
  padding: 0.65rem 0.8rem 0.65rem 1rem;

  background: rgba(7, 18, 29, 0.85);
}
.professional-profile-status {
  color: rgba(255, 255, 255, 0.68);
  font-size: 0.8rem;
}
.professional-profile-controls {
  display: inline-flex;
  align-items: center;
  gap: 0.35rem;
}
.professional-profile-controls button {
  display: inline-grid;
  width: 30px;
  height: 30px;
  place-items: center;

  border-radius: 4px;
  background: rgba(0, 212, 255, 0.08);
  color: #00D4FF;
  cursor: pointer;
  font-size: 1rem;
}
.professional-profile-controls button:disabled {
  cursor: not-allowed;
  opacity: 0.38;
}
.professional-profile-controls button:not(:disabled):hover,
.professional-profile-controls button:not(:disabled):focus-visible {
  background: rgba(0, 212, 255, 0.2);
}
#resumePageIndicator {
  min-width: 42px;
  color: rgba(255, 255, 255, 0.7);
  font-size: 0.78rem;
  text-align: center;
}
.professional-profile-canvas-wrap {
  min-height: 380px;
  max-height: 760px;
  overflow: auto;
  padding: 1rem;
  background: linear-gradient(135deg, rgba(0, 212, 255, 0.035), rgba(139, 92, 246, 0.04));
}
.professional-profile-page-frame {
  display: grid;
  width: 100%;
  place-items: start center;
}
#resumeCanvas {
  display: block;
  max-width: none;
  height: auto;
  box-shadow: 0 10px 28px rgba(0, 0, 0, 0.45);
}
.professional-profile-preview {
  display: block;
  width: min(100%, 612px);
  height: auto;
  box-shadow: 0 10px 28px rgba(0, 0, 0, 0.45);
}
.professional-profile-page-frame > [hidden] {
  display: none;
}
.professional-profile-fallback {
  padding: 0.75rem 1rem;
  color: rgba(255, 255, 255, 0.52);
  font-size: 0.75rem;
  text-align: center;
}
.professional-profile-fallback a {
  color: #00D4FF;
}
@media (max-width: 768px) {
  .professional-profile {
    padding: 4rem 16px;
  }
  .professional-profile-inner {
    grid-template-columns: 1fr;
    gap: 2rem;
  }
  .professional-profile-canvas-wrap {
    min-height: 0;
    max-height: none;
    overflow-x: hidden;
    overflow-y: visible;
    padding: 0.5rem;
  }
  .professional-profile-page-frame {
    place-items: start center;
  }
  #resumeCanvas,
  .professional-profile-preview {
    width: 100% !important;
    max-width: 100% !important;
    height: auto !important;
  }
  .professional-profile-toolbar {
    align-items: flex-start;
    flex-direction: column;
  }
  .professional-profile-controls {
    width: 100%;
    justify-content: flex-end;
  }
}

/* ClineFlow Featured Callout */
.clineflow-callout {
  padding: 0 0 6rem;
  background: linear-gradient(180deg, #000 0%, #050510 50%, #000 100%);
  position: relative;
  overflow: hidden;
}
.clineflow-callout::before {
  content: "";
  position: absolute;
  top: 0;
  left: 50%;
  transform: translateX(-50%);
  width: 600px;
  height: 600px;
  background: radial-gradient(circle, rgba(0,212,255,0.1) 0%, transparent 70%);
  pointer-events: none;
}
.clineflow-inner {
  max-width: 900px;
  margin: 0 auto;
  padding: 5rem 4rem 0;
  text-align: center;
  position: relative;
  z-index: 1;
}
.clineflow-hero {
  display: block;
  position: relative;
  z-index: 1;
  width: 100%;
  margin: 0;
  background: #000;
}
.clineflow-hero img {
  display: block;
  width: 100%;
  height: auto;
}
.clineflow-logo {
  width: 80px;
  height: 80px;
  border-radius: 50%;
  margin-bottom: 1.5rem;
  filter: invert(1);
  transition: all 0.3s ease;
}
.clineflow-logo:hover {
  transform: scale(1.1);
  filter: invert(1) drop-shadow(0 0 20px rgba(0,212,255,0.5));
}
.clineflow-badge {
  display: inline-block;
  background: linear-gradient(135deg, rgba(0,212,255,0.2), rgba(139,92,246,0.2));
  color: #00D4FF;
  padding: 0.5rem 1.5rem;
  border-radius: 50px;
  font-size: 0.85rem;
  font-weight: 600;
  margin-bottom: 2rem;

  letter-spacing: 0.1em;
}
.clineflow-title {
  font-family: 'Playfair Display', serif;
  font-size: 3.5rem;
  margin-bottom: 0.5rem;
  background: linear-gradient(135deg, #00D4FF, #8B5CF6);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}
.clineflow-tagline {
  font-size: 1.4rem;
  color: rgba(255,255,255,0.9);
  margin-bottom: 0.5rem;
}
.clineflow-subtitle {
  color: rgba(255,255,255,0.5);
  font-size: 1rem;
  margin-bottom: 2rem;
}
.clineflow-description {
  font-size: 1.15rem;
  line-height: 1.8;
  color: rgba(255,255,255,0.75);
  margin-bottom: 2.5rem;
}
.clineflow-features {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  gap: 1rem;
  margin-bottom: 2.5rem;
  text-align: left;
}
.clineflow-feature {
  display: flex;
  align-items: flex-start;
  gap: 0.75rem;
  padding: 0.75rem;
  background: rgba(0,212,255,0.05);
  border-radius: 8px;

}
.clineflow-feature::before {
  content: "→";
  color: #00D4FF;
  font-weight: bold;
}
.clineflow-feature span {
  color: rgba(255,255,255,0.8);
  font-size: 0.9rem;
}
.clineflow-quote {
  font-family: 'Playfair Display', serif;
  font-style: italic;
  font-size: 1.15rem;
  color: rgba(255,255,255,0.6);
  margin-bottom: 2rem;
  padding: 0 2rem;
}
.clineflow-positioning {
  font-size: 1rem;
  color: #00D4FF;
  font-weight: 500;
  margin-bottom: 0;
}
.clineflow-actions {
  display: flex;
  flex-wrap: wrap;
  justify-content: center;
  gap: 1.25rem;
  margin: 3.5rem 0 2.75rem;
}
.clineflow-cta {
  display: inline-flex;
  align-items: center;
  gap: 12px;
  padding: 16px 36px;
  font-size: 1.1rem;
  font-weight: 600;
  text-decoration: none;
  border-radius: 50px;
  background: linear-gradient(135deg, #00D4FF, #8B5CF6);
  color: #000;
  transition: all 0.3s ease;
  box-shadow: 0 0 30px rgba(0, 212, 255, 0.3);
}
.clineflow-cta:hover {
  transform: translateY(-2px);
  box-shadow: 0 0 50px rgba(0, 212, 255, 0.5), 0 0 80px rgba(139, 92, 246, 0.3);
}
.clineflow-stars {
  display: block;
  margin-top: 1.5rem;
  color: rgba(255,255,255,0.5);
  font-size: 0.9rem;
}

/* Focused ClineFlow installer */
.clineflow-callout.clineflow-installer {
  margin: clamp(2.5rem, 5vw, 5rem) 0;
  padding: clamp(3rem, 6vw, 6rem) clamp(1rem, 2.5vw, 3.25rem);
  background: #03090d;
}
.clineflow-installer::before {
  display: none;
}
.clineflow-installer-shell {
  width: min(100%, 1480px);
  margin: 0 auto;
}
.clineflow-installer-inner {
  width: 100%;
  position: relative;
  z-index: 1;
}
.clineflow-installer-hero {
  width: 100%;
  margin: 0 0 clamp(3rem, 6vw, 6rem);

}
.clineflow-installer-hero img {
  aspect-ratio: 16 / 9;
  object-fit: cover;
}
.clineflow-wordmark {
  display: inline-block;
  color: #eaf6ff;
  font-family: Inter, sans-serif;
  font-size: clamp(3.75rem, 8vw, 8rem);
  font-weight: 900;
  letter-spacing: -0.09em;
  line-height: 0.85;
  text-decoration: none;
}
.clineflow-wordmark:hover,
.clineflow-wordmark:focus-visible {
  color: #fff;
  outline: none;
}
.clineflow-installer h3 {
  max-width: 1120px;
  margin: clamp(4rem, 8vw, 8rem) 0 clamp(1.5rem, 3vw, 2.5rem);
  color: #eaf6ff;
  font-family: Inter, sans-serif;
  font-size: clamp(2rem, 3.2vw, 3.25rem);
  font-weight: 500;
  letter-spacing: -0.045em;
  line-height: 1.32;
}
.clineflow-installer h3 span {
  color: #00bfff;
}
.clineflow-explainer {
  max-width: 780px;
  margin: 0 0 clamp(3rem, 6vw, 5.5rem);
  color: rgba(234, 246, 255, 0.74);
  font: 400 clamp(1rem, 1.35vw, 1.15rem)/1.7 Inter, sans-serif;
}
.clineflow-explainer p { margin: 0; }
.clineflow-explainer p + p { margin-top: .8rem; color: #a8c2d0; }
.clineflow-installer-panel {
  padding: clamp(1.75rem, 3.25vw, 4rem);
  background: linear-gradient(115deg, #0b2d45 0%, #0b2538 100%);


}
.clineflow-installer-panel > p {
  margin: 0 0 1.7rem;
  color: #42a9ff;
  font-family: Inter, sans-serif;
  font-size: clamp(0.85rem, 1.2vw, 1.1rem);
  font-weight: 800;
  letter-spacing: 0.18em;
  text-transform: uppercase;
}
.clineflow-prompt-wrap {
  display: flex;
  align-items: flex-start;
  gap: 1rem;
  padding: 1.35rem 1.5rem;
  background: #030e1b;

  border-radius: 7px;
}
.clineflow-prompt-wrap code {
  flex: 1;
  color: #d5eaff;
  font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
  font-size: clamp(0.9rem, 1.3vw, 1.15rem);
  line-height: 1.55;
  overflow-wrap: anywhere;
}
.clineflow-copy-button {
  flex: 0 0 auto;
  padding: 0.65rem 1rem;
  color: #d9efff;
  background: #123d5b;

  border-radius: 6px;
  cursor: pointer;
  font: 700 0.9rem Inter, sans-serif;
}
.clineflow-copy-button:hover,
.clineflow-copy-button:focus-visible {
  background: #18567e;
  outline: 2px solid #00bfff;
  outline-offset: 2px;
}
.clineflow-agent-compatibility {
  margin: clamp(2.5rem, 5vw, 5rem) 0 0;
  text-align: center;
}
.clineflow-agent-compatibility img {
  display: block;
  width: 100%;
  height: auto;
}
.clineflow-agent-compatibility figcaption {
  margin-top: 1.25rem;
  color: rgba(234, 246, 255, 0.82);
  font: 600 clamp(1rem, 1.5vw, 1.2rem)/1.45 Inter, sans-serif;
}
.clineflow-masterclass {
  max-width: 560px;
  margin: clamp(2rem, 4vw, 3.5rem) auto 0;
  text-align: center;
}
.clineflow-masterclass p {
  margin: 0 0 1rem;
  color: rgba(234, 246, 255, 0.78);
  font: 600 clamp(1rem, 1.5vw, 1.2rem)/1.45 Inter, sans-serif;
}
.clineflow-masterclass-divider {
  width: 100%;
  height: 1px;
  margin-bottom: 1.1rem;
  background: linear-gradient(90deg, #00bfff 0%, rgba(0, 191, 255, 0.12) 100%);
}
.clineflow-masterclass-cta {
  display: inline-flex;
  align-items: center;
  gap: 0.65rem;
  padding: 0.9rem 1.1rem;
  color: #00121d;
  background: #00bfff;

  border-radius: 4px;
  box-shadow: 0 0 28px rgba(0, 191, 255, 0.23);
  font: 800 clamp(1rem, 1.4vw, 1.15rem)/1.35 Inter, sans-serif;
  text-decoration: none;
  transition: background 180ms ease, box-shadow 180ms ease, transform 180ms ease;
}
.clineflow-masterclass-cta span {
  font-size: 1.2em;
  line-height: 1;
}
.clineflow-masterclass-cta:hover,
.clineflow-masterclass-cta:focus-visible {
  background: #63dcff;
  box-shadow: 0 0 36px rgba(0, 191, 255, 0.42);
  outline: none;
  transform: translateY(-2px);
}
@media (max-width: 700px) {
  .clineflow-wordmark { letter-spacing: -0.07em; }
  .clineflow-installer h3 { margin-top: 4rem; }
  .clineflow-prompt-wrap { flex-direction: column; }
  .clineflow-copy-button { width: 100%; }
  .clineflow-masterclass { max-width: none; }
  .clineflow-masterclass-cta { width: 100%; justify-content: center; }
}

/* MemeArcade Featured App Callout */
.meme-arcade-callout {
  padding: 6rem 4rem;
  position: relative;
  overflow: hidden;
  background:
    radial-gradient(circle at 16% 18%, rgba(234, 56, 255, 0.22), transparent 32%),
    radial-gradient(circle at 84% 28%, rgba(0, 212, 255, 0.16), transparent 30%),
    linear-gradient(180deg, #07010d 0%, #0e0520 50%, #04060f 100%);


}
.meme-arcade-inner {
  max-width: 1100px;
  margin: 0 auto;
  position: relative;
  z-index: 1;
  text-align: center;
}
.meme-arcade-icon {
  display: block;
  width: min(100%, 210px);
  height: auto;
  margin: -1rem auto 0.25rem;
  filter: drop-shadow(0 0 30px rgba(234, 56, 255, 0.55));
}
.meme-arcade-badge {
  display: inline-block;
  margin-bottom: 1.5rem;
  padding: 0.5rem 1.5rem;

  border-radius: 999px;
  background: linear-gradient(135deg, rgba(234, 56, 255, 0.2), rgba(0, 212, 255, 0.16));
  color: #f3a8ff;
  font-size: 0.78rem;
  font-weight: 700;
  letter-spacing: 0.12em;
}
.meme-arcade-callout h3 {
  max-width: 840px;
  margin: 0 auto 1.25rem;
  font-family: 'Playfair Display', serif;
  font-size: clamp(2.5rem, 5vw, 4.25rem);
  line-height: 1.04;
  background: linear-gradient(135deg, #fff 12%, #f16bff 55%, #00d4ff 100%);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}
.meme-arcade-description {
  max-width: 760px;
  margin: 0 auto 2rem;
  color: rgba(255,255,255,0.8);
  font-size: 1.14rem;
  line-height: 1.75;
}
.meme-arcade-technology {
  max-width: 760px;
  margin: -0.5rem auto 2rem;
  color: #c9b6db;
  font: 600 .78rem/1.6 Inter, sans-serif;
  letter-spacing: .1em;
  text-transform: uppercase;
}
.meme-arcade-cta {
  display: inline-flex;
  align-items: center;
  gap: 0.65rem;
  padding: 16px 36px;
  border-radius: 999px;
  background: linear-gradient(135deg, #f04dff, #00d4ff);
  box-shadow: 0 0 32px rgba(234, 56, 255, 0.35), 0 0 44px rgba(0, 212, 255, 0.16);
  color: #08000f;
  font-size: 1.05rem;
  font-weight: 800;
  transition: transform 0.25s ease, box-shadow 0.25s ease;
}
.meme-arcade-cta:hover,
.meme-arcade-cta:focus-visible {
  transform: translateY(-3px);
  box-shadow: 0 0 46px rgba(234, 56, 255, 0.56), 0 0 68px rgba(0, 212, 255, 0.3);
}
.meme-arcade-gallery {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 1.5rem;
  margin-top: 4rem;
}
.meme-arcade-screen-card {
  margin: 0;
}
.meme-arcade-screen-card img {
  display: block;
  width: min(100%, 255px);
  height: auto;
  margin: 0 auto;

  border-radius: 22px;
  box-shadow: 0 20px 45px rgba(0,0,0,0.48), 0 0 28px rgba(0, 212, 255, 0.14);
}
.meme-arcade-screen-card figcaption {
  margin-top: 0.9rem;
  color: rgba(255,255,255,0.78);
  font-size: 0.95rem;
  font-weight: 600;
}

/* Waken AI Featured Callout */
.waken-callout {
  padding: 6rem 4rem;
  background: linear-gradient(180deg, #000 0%, #051015 50%, #000 100%);
  position: relative;
  overflow: hidden;


}
.waken-callout::before {
  content: "";
  position: absolute;
  top: 50%;
  left: 50%;
  transform: translate(-50%, -50%);
  width: 800px;
  height: 800px;
  background: radial-gradient(ellipse at center, rgba(0,212,255,0.08) 0%, transparent 60%);
  pointer-events: none;
}
.waken-inner {
  max-width: 1000px;
  margin: 0 auto;
  position: relative;
  z-index: 1;
}
.waken-header {
  text-align: center;
  margin-bottom: 3rem;
}
.waken-logo {
  max-width: 280px;
  height: auto;
  filter: invert(1) brightness(1.2);
  margin-bottom: 1.5rem;
  transition: all 0.3s ease;
}
.waken-logo:hover {
  filter: invert(1) brightness(1.4);
  transform: scale(1.02);
}
.waken-tagline {
  font-family: 'Playfair Display', serif;
  font-size: 1.8rem;
  color: rgba(255,255,255,0.9);
  margin-bottom: 0.5rem;
}
.waken-subtitle {
  color: rgba(255,255,255,0.5);
  font-size: 1rem;
  margin-bottom: 1.5rem;
}
.waken-description {
  font-size: 1.1rem;
  line-height: 1.8;
  color: rgba(255,255,255,0.7);
  max-width: 700px;
  margin: 0 auto 2rem;
  text-align: center;
}
.waken-video-container {
  position: relative;
  padding-top: 56.25%;
  background: linear-gradient(135deg, #0a0a0a 0%, #0a1520 100%);
  border-radius: 16px;
  overflow: hidden;
  max-width: 900px;
  margin: 0 auto 2rem;
  box-shadow: 0 20px 60px rgba(0,212,255,0.15);

}
.waken-video-container iframe {
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;

}
.waken-quote {
  font-family: 'Playfair Display', serif;
  font-style: italic;
  font-size: 1.2rem;
  color: rgba(255,255,255,0.6);
  text-align: center;
  margin-bottom: 1.5rem;
  padding: 0 2rem;
}
.waken-positioning {
  font-size: 0.95rem;
  color: #00D4FF;
  font-weight: 500;
  text-align: center;
  margin-bottom: 2rem;
}
.waken-cta {
  display: inline-flex;
  align-items: center;
  gap: 12px;
  padding: 14px 32px;
  font-size: 1rem;
  font-weight: 600;
  text-decoration: none;
  border-radius: 50px;
  background: linear-gradient(135deg, rgba(0,212,255,0.15), rgba(139,92,246,0.15));
  color: #00D4FF;

  transition: all 0.3s ease;
}
.waken-cta:hover {
  background: linear-gradient(135deg, rgba(0,212,255,0.25), rgba(139,92,246,0.25));
  box-shadow: 0 0 30px rgba(0, 212, 255, 0.3);
  transform: translateY(-2px);
}
.waken-footer {
  text-align: center;
  margin-top: 2rem;
}

/* Waken Callout Mobile */
@media (max-width: 768px) {
  .waken-callout {
    padding: 3rem 16px;
  }
  .waken-logo {
    max-width: 200px;
  }
  .waken-tagline {
    font-size: 1.4rem;
  }
  .waken-video-container {
    border-radius: 0;
    margin: 0 -16px 2rem;
    max-width: calc(100% + 32px);
  }
}

/* Apple WWDC14 Ultrakam Recognition */
.wwdc14-feature {
  padding: 6rem 4rem;
  background: linear-gradient(135deg, #07111c 0%, #0a0a0a 55%, #10131b 100%);


}
.wwdc14-inner {
  max-width: 1200px;
  margin: 0 auto;
  display: grid;
  grid-template-columns: minmax(0, 1fr) minmax(380px, 1.2fr);
  gap: 2.5rem 4rem;
  align-items: center;
}
.wwdc14-eyebrow {
  color: #00D4FF;
  font-size: 0.75rem;
  font-weight: 700;
  letter-spacing: 0.14em;
  text-transform: uppercase;
}
.wwdc14-copy h2 {
  margin: 0.7rem 0;
  color: #fff;
  font-family: 'Playfair Display', serif;
  font-size: clamp(2.15rem, 4vw, 3.5rem);
  line-height: 1.08;
}
.wwdc14-subtitle {
  color: #00D4FF;
  font-size: 1.1rem;
  font-weight: 600;
  line-height: 1.5;
}
.wwdc14-description {
  margin-top: 1.25rem;
  color: rgba(255, 255, 255, 0.73);
  font-size: 1.05rem;
  line-height: 1.75;
}
.wwdc14-copy blockquote {
  margin: 1.5rem 0;
  padding-left: 1.1rem;

  color: #fff;
  font-family: 'Playfair Display', serif;
  font-size: 1.25rem;
  font-style: italic;
  line-height: 1.45;
}
.wwdc14-journey {
  display: flex;
  flex-wrap: wrap;
  gap: 0.65rem;
  margin: 1.5rem 0;
}
.wwdc14-journey span {
  display: inline-flex;
  align-items: center;
  padding: 0.45rem 0.7rem;

  border-radius: 999px;
  color: rgba(255, 255, 255, 0.72);
  font-size: 0.78rem;
}
.wwdc14-journey span:not(:last-child)::after {
  content: '→';
  margin-left: 0.65rem;
  color: #00D4FF;
}
.wwdc14-actions {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 0.8rem;
}
.wwdc14-btn {
  display: inline-flex;
  padding: 0.8rem 1rem;

  border-radius: 6px;
  color: #00D4FF;
  font-size: 0.84rem;
  font-weight: 700;
  transition: background 0.25s ease, transform 0.25s ease;
}
.wwdc14-btn-primary {
  background: #00D4FF;

  color: #00131a;
}
.wwdc14-text-link {
  color: rgba(255, 255, 255, 0.7);
  font-size: 0.85rem;
}
.wwdc14-btn:hover,
.wwdc14-btn:focus-visible {
  background: rgba(0, 212, 255, 0.16);
  transform: translateY(-2px);
}
.wwdc14-btn-primary:hover,
.wwdc14-btn-primary:focus-visible {
  background: #5be6ff;
}
.wwdc14-text-link:hover,
.wwdc14-text-link:focus-visible {
  color: #00D4FF;
}
.wwdc14-visuals {
  position: relative;
}
.wwdc14-slide-link {
  display: block;
  color: rgba(255, 255, 255, 0.58);
  font-size: 0.78rem;
  text-align: center;
}
.wwdc14-slide {
  display: block;
  width: 100%;
  height: auto;

  border-radius: 8px;
  box-shadow: 0 22px 55px rgba(0, 0, 0, 0.42);
  transition: transform 0.25s ease, box-shadow 0.25s ease;
}
.wwdc14-slide-link:hover .wwdc14-slide,
.wwdc14-slide-link:focus-visible .wwdc14-slide {
  box-shadow: 0 24px 60px rgba(0, 0, 0, 0.5), 0 0 35px rgba(0, 212, 255, 0.18);
  transform: translateY(-4px);
}
.wwdc14-icon-proof {
  position: absolute;
  right: -1rem;
  bottom: -1.7rem;
  display: flex;
  align-items: center;
  gap: 0.8rem;
  padding: 0.7rem;
  background: #07111c;

  border-radius: 8px;
  box-shadow: 0 12px 32px rgba(0, 0, 0, 0.45);
}
.wwdc14-icon-proof img {
  width: 76px;
  height: 76px;
  border-radius: 10px;
}
.wwdc14-icon-proof p {
  color: rgba(255, 255, 255, 0.72);
  font-size: 0.74rem;
  line-height: 1.45;
}
.wwdc14-icon-proof strong {
  color: #00D4FF;
}
.wwdc14-proof {
  grid-column: 1 / -1;
  overflow: hidden;

  border-radius: 8px;
  background: rgba(255, 255, 255, 0.035);
}
.wwdc14-proof summary {
  padding: 1rem 1.25rem;
  color: #fff;
  cursor: pointer;
  font-weight: 600;
}
.wwdc14-proof summary::marker {
  color: #00D4FF;
}
.wwdc14-proof-content {
  padding: 0 1.25rem 1.25rem;
}
.wwdc14-proof-content p {
  margin-bottom: 1rem;
  color: rgba(255, 255, 255, 0.65);
  line-height: 1.65;
}
.wwdc14-proof-content img {
  display: block;
  width: min(100%, 860px);

}
@media (max-width: 768px) {
  .wwdc14-feature {
    padding: 4rem 16px;
  }
  .wwdc14-inner {
    grid-template-columns: 1fr;
    gap: 2rem;
  }
  .wwdc14-icon-proof {
    position: static;
    width: fit-content;
    margin: 1rem auto 0;
  }
  .wwdc14-proof {
    grid-column: auto;
  }
  .wwdc14-journey span:not(:last-child)::after {
    content: '';
    margin: 0;
  }
}

/* AI Copyright Weights Citations */
.featured-book-section {
  padding: 6rem 4rem;
  background: linear-gradient(135deg, #080b12 0%, #0b1930 52%, #10101d 100%);


}
.featured-book-inner {
  max-width: 1080px;
  margin: 0 auto;
  display: grid;
  grid-template-columns: minmax(0, 1fr) minmax(250px, 0.62fr);
  align-items: center;
  gap: 3rem 5rem;
}
.featured-book-section--cover-first .featured-book-copy {
  grid-column: 2;
  grid-row: 1;
}
.featured-book-section--cover-first .featured-book-cover-link {
  grid-column: 1;
  grid-row: 1;
}
.featured-book-eyebrow {
  display: block;
  color: #00D4FF;
  font-size: 0.72rem;
  font-weight: 700;
  letter-spacing: 0.14em;
  text-transform: uppercase;
}
.featured-book-copy h2 {
  margin: 0.65rem 0 0.9rem;
  color: #fff;
  font-family: 'Playfair Display', serif;
  font-size: clamp(2rem, 4.6vw, 3.55rem);
  line-height: 1.08;
}
.featured-book-subtitle {
  margin-bottom: 1.25rem;
  color: rgba(0,212,255,0.84);
  font-size: 1.05rem;
  line-height: 1.5;
}
.featured-book-description {
  max-width: 650px;
  color: rgba(255,255,255,0.76);
  font-size: 1.05rem;
  line-height: 1.75;
}
.featured-book-cta {
  display: inline-flex;
  gap: 0.5rem;
  margin-top: 1.75rem;
  padding: 13px 26px;

  border-radius: 999px;
  color: #00D4FF;
  font-weight: 700;
  transition: background 0.25s ease, box-shadow 0.25s ease, transform 0.25s ease;
}
.featured-book-actions {
  display: flex;
  flex-wrap: wrap;
  gap: 0.9rem;
  margin-top: 1.75rem;
}
.featured-book-cta {
  margin-top: 0;
}
.featured-book-ebook {
  display: inline-flex;
  align-items: center;
  gap: 0.5rem;
  padding: 13px 26px;

  border-radius: 999px;
  color: rgba(255,255,255,0.9);
  font-weight: 700;
  transition: background 0.25s ease, border-color 0.25s ease, transform 0.25s ease;
}
.featured-book-cover-link {
  display: block;
  justify-self: center;
}
.featured-book-cover {
  display: block;
  width: min(100%, 330px);
  height: auto;

  box-shadow: 0 24px 55px rgba(0,0,0,0.45), 0 0 35px rgba(0,212,255,0.12);
  transition: transform 0.25s ease, box-shadow 0.25s ease;
}
.featured-book-cta:hover,
.featured-book-cta:focus-visible {
  background: rgba(0,212,255,0.12);
  box-shadow: 0 0 28px rgba(0,212,255,0.18);
  transform: translateY(-2px);
}
.featured-book-ebook:hover,
.featured-book-ebook:focus-visible {

  background: rgba(255,255,255,0.08);
  transform: translateY(-2px);
}
.featured-book-cover-link:hover .featured-book-cover,
.featured-book-cover-link:focus-visible .featured-book-cover {
  box-shadow: 0 28px 65px rgba(0,0,0,0.5), 0 0 42px rgba(0,212,255,0.28);
  transform: translateY(-4px);
}
@media (max-width: 768px) {
  .featured-book-section {
    padding: 4rem 16px;
  }
  .featured-book-inner {
    grid-template-columns: 1fr;
    gap: 2rem;
    justify-items: center;
  }
  .featured-book-copy {
    text-align: center;
  }
  .featured-book-actions {
    justify-content: center;
  }
  .featured-book-cover-link {
    width: fit-content;
    justify-self: center;
    margin-inline: auto;
  }
  .featured-book-section--cover-first .featured-book-copy,
  .featured-book-section--cover-first .featured-book-cover-link {
    grid-column: auto;
    grid-row: auto;
  }
  .featured-book-cover-link {
    grid-row: 2;
  }
  .featured-book-section--cover-first .featured-book-copy {
    grid-row: 1;
  }
  .featured-book-section--cover-first .featured-book-cover-link {
    grid-row: 2;
  }
  .featured-book-cover {
    width: min(100%, 290px);
    margin-inline: auto;
  }
}

.citations-section {
  padding: 6rem 4rem;
  background: linear-gradient(135deg, #061522 0%, #080b12 55%, #10101d 100%);


}
.citations-inner {
  max-width: 1100px;
  margin: 0 auto;
  display: grid;
  grid-template-columns: minmax(0, 1fr) minmax(260px, 0.72fr);
  gap: 2rem 4rem;
  align-items: center;
}
.citations-intro {
  max-width: 620px;
}
.citations-eyebrow,
.citation-source {
  display: block;
  color: #00D4FF;
  font-size: 0.72rem;
  font-weight: 700;
  letter-spacing: 0.14em;
  text-transform: uppercase;
}
.citations-intro h3 {
  margin: 0.65rem 0 1.15rem;
  color: #fff;
  font-family: 'Playfair Display', serif;
  font-size: clamp(2.25rem, 5vw, 3.75rem);
  line-height: 1.05;
}
.citations-intro p {
  color: rgba(255,255,255,0.76);
  font-size: 1.08rem;
  line-height: 1.75;
}
.citations-intro .citations-context {
  margin-top: 1rem;
  color: rgba(255,255,255,0.52);
  font-size: 0.95rem;
}
.citations-cta {
  display: inline-flex;
  margin-top: 1.75rem;
  padding: 13px 26px;

  border-radius: 999px;
  color: #00D4FF;
  font-weight: 700;
  transition: background 0.25s ease, box-shadow 0.25s ease, transform 0.25s ease;
}
.citations-cover-link {
  display: block;
  color: rgba(255,255,255,0.65);
  font-size: 0.85rem;
  text-align: center;
}
.citations-cover {
  display: block;
  width: min(100%, 360px);
  height: auto;
  margin: 0 auto 1rem;

  box-shadow: 0 24px 55px rgba(0,0,0,0.45), 0 0 35px rgba(0,212,255,0.12);
  transition: transform 0.25s ease, box-shadow 0.25s ease;
}
.citation-house-card {
  grid-column: 1 / -1;
  display: block;
  padding: 2rem;
  background: rgba(0,212,255,0.06);

  border-radius: 12px;
}
.citation-house-card h3,
.citation-card h3 {
  margin: 0.65rem 0;
  color: #fff;
  font-family: 'Playfair Display', serif;
  line-height: 1.25;
}
.citation-house-card h3 {
  font-size: 1.5rem;
}
.citation-house-card p {
  margin-bottom: 1rem;
  color: rgba(255,255,255,0.66);
}
.citation-grid {
  grid-column: 1 / -1;
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 1rem;
}
.citation-card {
  display: flex;
  min-height: 170px;
  padding: 1.5rem;
  flex-direction: column;

  border-radius: 10px;
  background: rgba(255,255,255,0.035);
}
.citation-card h3 {
  font-size: 1.08rem;
}
.citation-link {
  display: block;
  margin-top: auto;
  color: #00D4FF;
  font-size: 0.88rem;
  font-weight: 600;
}
.citations-cta:hover,
.citations-cta:focus-visible {
  background: rgba(0,212,255,0.12);
  box-shadow: 0 0 28px rgba(0,212,255,0.18);
  transform: translateY(-2px);
}
.citations-cover-link:hover .citations-cover,
.citations-cover-link:focus-visible .citations-cover {
  box-shadow: 0 28px 65px rgba(0,0,0,0.5), 0 0 42px rgba(0,212,255,0.28);
  transform: translateY(-4px);
}
.citation-feature { padding: 0; background: #0d0c1d; }
.citation-feature-inner { display: grid; grid-template-columns: minmax(0,1.15fr) minmax(260px,.72fr); gap: clamp(32px,6vw,92px); align-items: center; width: 100%; padding: clamp(48px,6vw,88px) max(24px, calc((100vw - 1224px) / 2)); background: radial-gradient(ellipse at 100% 48%, rgba(31,174,255,.15), transparent 50%), radial-gradient(ellipse at 0 0, rgba(189,105,210,.13), transparent 52%), #121027; }
.citation-feature .citations-intro { max-width: 670px; }
.citation-feature .citations-eyebrow { color: #79e6ff; }
.citation-feature .citations-intro h2 { margin: .6rem 0 1.15rem; color: #fff; font: 500 clamp(2.25rem,5vw,4.4rem)/1.04 var(--font-sans); letter-spacing: -.05em; text-wrap: balance; }
.citation-feature .citations-intro p { color: #ddd7e8; }
.citation-feature .citations-intro .citations-context { color: #aaa1bd; }
.citation-feature-actions { display: flex; flex-wrap: wrap; gap: 12px 24px; margin-top: 1.75rem; }
.citation-feature .citations-cta { margin-top: 0; padding: 0; color: #79e6ff; border-radius: 0; }
.citation-feature .citation-feature-overview { color: #e4b8df; }
.citation-feature .citations-cover { width: min(100%, 420px); border-radius: 5px; }
.citation-feature .citations-cover-link { justify-self: end; }
@media (max-width: 768px) { .citation-feature-inner { grid-template-columns: minmax(0,1fr); gap: 32px; padding: 40px 24px; } .citation-feature .citations-cover-link { justify-self: center; } .citation-feature .citations-cover { width: min(100%, 315px); } }
.citation-house-card:hover,
.citation-house-card:focus-visible,
.citation-card:hover,
.citation-card:focus-visible {

  background: rgba(0,212,255,0.09);
}
@media (max-width: 768px) {
  .citations-section {
    padding: 4rem 16px;
  }
  .citations-inner {
    grid-template-columns: 1fr;
    gap: 2.5rem;
  }
  .citations-cover {
    width: min(100%, 315px);
  }
  .citation-house-card,
  .citation-grid {
    grid-column: auto;
  }
  .citation-grid {
    grid-template-columns: 1fr;
  }
}

/* AI Art Row (before Books) */
.ai-art-row {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 1.5rem;
  padding: 2rem;
  max-width: 1000px;
  margin: 0 auto;
}
.art-video {
  border-radius: 12px;
  overflow: hidden;
}
.art-video iframe {
  width: 100%;
  aspect-ratio: 16/9;
  border-radius: 8px;
  box-shadow: 0 20px 60px rgba(0,212,255,0.15);

}

/* Interviews Section */
.interviews-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(350px, 1fr));
  gap: 1.5rem;
  padding: 2rem 2rem 0 2rem;
  max-width: 1200px;
  margin: 0 auto;
}
.interview-card {
  background: #0a0a0a;
  border-radius: 12px;
  overflow: hidden;

  transition: all 0.3s ease;
}
.interview-card:hover {

  box-shadow: 0 0 20px rgba(0, 212, 255, 0.1);
}
.interview-card iframe {
  width: 100%;
  aspect-ratio: 16/9;
  box-shadow: 0 20px 60px rgba(0,212,255,0.15);

}
.interview-info {
  padding: 1rem;
}
.interview-info h4 {
  color: #fff;
  font-family: 'Playfair Display', serif;
  font-size: 1.1rem;
  margin-bottom: 0.5rem;
}
.interview-info p {
  color: #888;
  font-size: 0.85rem;
}

/* Responsive - Mobile Full Width for Video Sections */
@media (max-width: 768px) {
  /* Hero portrait - larger on mobile */
  .hero-portrait img {
    width: 220px;
    height: 300px;
    border-radius: 12px;
  }

  /* Full width cards - NO padding, full bleed */
  .impact-card, .project-card {
    grid-template-columns: 1fr;
    direction: ltr !important;
    padding: 0;
    gap: 0;
    margin: 0;
  }
  .impact-card > *, .project-card > * {
    direction: ltr !important;
  }
  .impact-card .card-content,
  .project-card .card-content {
    padding: 16px;
  }

  /* Full width video iframes - truly edge to edge */
  .impact-card .card-video,
  .project-card .card-video,
  .innovation-card .card-video {
    margin: 0;
    width: 100%;
  }
  .impact-card .card-video iframe,
  .project-card .card-video iframe,
  .innovation-card .card-video iframe {
    border-radius: 0;
  }

  /* Innovation grid - full width */
  .innovation-grid {
    grid-template-columns: 1fr;
    padding: 0;
    gap: 0;
  }
  .innovation-card {
    border-radius: 0;
    margin: 0;
    width: 100%;
  }
  .innovation-card .card-content {
    padding: 16px;
  }

  /* Interviews grid full width */
  .interviews-grid {
    grid-template-columns: 1fr;
    padding: 0;
    gap: 0;
    max-width: 100%;
  }
  .interview-card {
    border-radius: 0;
    margin: 0;
    width: 100%;
  }
  .interview-card iframe {
    border-radius: 0;
  }
  .interview-info {
    padding: 12px 16px;
  }

  /* Filmography full width */
  .filmography .film-grid {
    grid-template-columns: 1fr;
    padding: 0;
    gap: 0;
  }
  .film-video {
    margin: 0;
    width: 100%;
  }
  .film-video iframe {
    border-radius: 0;
  }
  .film-video .video-title {
    padding: 8px 16px;
  }

  /* Bio section padding */
  .bio-section {
    padding: 3rem 16px;
  }
  .bio-headline {
    font-size: 1.8rem;
  }

  /* ClineFlow padding */
  .clineflow-callout {
    padding: 0 0 3rem;
  }
  .clineflow-inner {
    padding: 3rem 16px 0;
  }
  .clineflow-title {
    font-size: 2.5rem;
  }
  .clineflow-features {
    grid-template-columns: 1fr;
  }
  .meme-arcade-callout {
    padding: 4rem 16px;
  }
  .meme-arcade-icon {
    width: min(100%, 170px);
  }
  .meme-arcade-gallery {
    grid-template-columns: 1fr;
    gap: 2.5rem;
    margin-top: 3rem;
  }
  .meme-arcade-screen-card img {
    width: min(100%, 280px);
  }

  /* Section headers - minimal padding */
  .section-header {
    padding: 0 16px;
  }

  /* Section padding */
  .section {
    padding: 60px 0;
  }

  /* AI Art Row full width */
  .ai-art-row {
    grid-template-columns: 1fr;
    padding: 0;
    gap: 0;
    max-width: 100%;
  }
  .art-video {
    border-radius: 0;
    margin: 0;
    width: 100%;
  }
  .art-video iframe {
    border-radius: 0;
  }

  /* Books grid - single column on mobile */
  .books-grid {
    grid-template-columns: 1fr;
    padding: 0 16px;
  }
  .book-card:last-child:nth-child(odd) {
    grid-column: auto;
    width: auto;
  }

  /* Press grids - some padding */
  .press-grid {
    padding: 0 16px;
  }

}

/* Selected Work gateway */
.selected-work-gateway {
  padding: 88px 24px;
  background: #050505;

}
.selected-work-gateway-inner {
  max-width: 960px;
  margin: 0 auto;
  text-align: center;
}
.selected-work-gateway h2 {
  margin: 14px 0 36px;
  font-family: 'Playfair Display', serif;
  font-size: clamp(2.2rem, 4vw, 3.75rem);
  color: #fff;
}
.selected-work-grid {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 12px;
}
.selected-work-link {
  display: flex;
  align-items: center;
  justify-content: space-between;
  min-height: 62px;
  padding: 0 20px;
  color: #eaf8ff;

  border-radius: 8px;
  text-decoration: none;
  font-size: 0.95rem;
  transition: border-color 180ms ease, background 180ms ease, color 180ms ease;
}
.selected-work-link span {
  color: #00c2ff;
  font-size: 1.2rem;
}
.selected-work-link:hover,
.selected-work-link:focus-visible {
  color: #fff;
  background: rgba(0, 194, 255, 0.1);

  outline: none;
}
@media (max-width: 700px) {
  .selected-work-gateway { padding: 64px 16px; }
  .selected-work-grid { grid-template-columns: 1fr; }
}

/* Persistent booking CTA */
:root {
  --booking-bar-height: 72px;
}
body {
  padding-bottom: calc(var(--booking-bar-height) + 32px + env(safe-area-inset-bottom));
}
.booking-call-bar {
  position: fixed;
  z-index: 998;
  left: 50%;
  bottom: max(16px, env(safe-area-inset-bottom));
  width: min(calc(100% - 32px), 900px);
  transform: translateX(-50%);
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 24px;
  padding: 11px 11px 11px 22px;

  border-radius: 18px;
  background: rgba(8, 8, 12, 0.88);
  box-shadow: 0 18px 60px rgba(0, 0, 0, 0.5), 0 0 32px rgba(0, 212, 255, 0.08);
  -webkit-backdrop-filter: blur(18px) saturate(140%);
  backdrop-filter: blur(18px) saturate(140%);
}
.booking-call-copy {
  min-width: 0;
}
.booking-call-title {
  display: block;
  color: #fff;
  font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
  font-size: clamp(0.95rem, 1.6vw, 1.08rem);
  font-weight: 600;
  line-height: 1.3;
}
.booking-call-charity {
  display: block;
  margin-top: 0.12rem;
  color: #00d4ff;
  font-size: 0.76rem;
  font-weight: 700;
  letter-spacing: 0.025em;
  text-decoration: none;
}
.booking-call-charity:hover,
.booking-call-charity:focus-visible {
  color: #fff;
  text-decoration: underline;
}
.booking-call-cta {
  flex: 0 0 auto;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 0.5em;
  min-height: 50px;
  padding: 0 22px;

  border-radius: 12px;
  background: linear-gradient(135deg, #00d4ff, #8b5cf6);
  color: #050505;
  font-size: 0.86rem;
  font-weight: 700;
  letter-spacing: 0.01em;
  white-space: nowrap;
  box-shadow: 0 8px 24px rgba(0, 212, 255, 0.18);
  transition: transform 180ms ease, box-shadow 180ms ease, filter 180ms ease;
}
.booking-call-cta .fa-video {
  font-size: 0.96em;
}
.booking-call-arrow {
  margin-left: 0.05em;
}
.booking-call-cta:hover,
.booking-call-cta:focus-visible {
  color: #050505 !important;
  filter: brightness(1.08);
  transform: translateY(-1px);
  box-shadow: 0 10px 30px rgba(0, 212, 255, 0.28);
  outline: 2px solid #fff;
  outline-offset: 3px;
}
@media (max-width: 640px) {
  :root { --booking-bar-height: 105px; }
  body {
    padding-bottom: calc(var(--booking-bar-height) + 20px + env(safe-area-inset-bottom));
  }
  .booking-call-bar {
    bottom: max(10px, env(safe-area-inset-bottom));
    width: calc(100% - 20px);
    display: grid;
    justify-content: stretch;
    gap: 9px;
    padding: 12px;
    border-radius: 16px;
  }
  .booking-call-copy {
    padding: 0 3px;
  }
  .booking-call-title {
    font-size: 0.95rem;
  }
  .booking-call-cta {
    width: auto;
    min-height: 48px;
    border-radius: 11px;
  }
}
@media (prefers-reduced-motion: reduce) {
  .booking-call-cta { transition: none; }
}
'''

SIGNAL_STYLES = r'''
/* Signal & Craft: a shared editorial system with dimensional accents. */
:root {
  --ink: #070a0e; --surface: #0e141b; --line: #25313c;
  --paper: #f3f5f7; --muted: #a3b0bd; --cyan: #75e1f4;
  --blue: #75e1f4; --purple: #9e89ff;
  --ease: cubic-bezier(.2,.75,.2,1); --header-height: 82px;
}
html { scroll-padding-top: calc(var(--header-height) + 24px); }
body { background: var(--ink); color: var(--paper); padding: 0; overflow-wrap: break-word; }
[hidden] { display: none !important; }
main { outline: none; }
main > *, footer { scroll-margin-top: calc(var(--header-height) + 24px); }
main section[id], main article[id], footer[id] { scroll-margin-top: 0; }
button, a { -webkit-tap-highlight-color: transparent; }
button { font: inherit; cursor: pointer; }
a { color: var(--cyan); }
a:focus-visible, button:focus-visible, summary:focus-visible { outline: 2px solid var(--cyan); outline-offset: 5px; }
h1, h2, h3 { text-wrap: balance; }
p { text-wrap: pretty; }
img { max-width: 100%; }
.skip-link { position: fixed; top: -100px; left: 16px; z-index: 3000; background: var(--cyan); color: #070a0e; padding: 12px 24px; }
.skip-link:focus { top: 12px; }
.site-header { position: sticky; top: 0; z-index: 1000;  background: rgba(7,10,14,.96); }
.site-nav { width: min(1320px, calc(100% - 96px)); margin: auto; min-height: var(--header-height); display: flex; align-items: center; gap: 30px; }
.site-nav a { text-transform: none; letter-spacing: 0; padding: 12px 0; font-size: .875rem; color: #c8d1d9; }
.site-nav .site-identity { display: flex; gap: 14px; align-items: center; margin-right: auto; font-size: .9rem; color: var(--paper); font-weight: 600; }
.identity-mark { font-family: 'Playfair Display', Georgia, serif; font-size: 2.1rem; letter-spacing: -.08em; color: var(--cyan); line-height: 1; }
.desktop-links { display: flex; gap: clamp(10px,1.75vw,28px); align-items: center; }
.desktop-links .nav-link { position: relative; }
.desktop-links .nav-link.is-current { color: var(--paper); }
.desktop-links .nav-link.is-current::after { content: ""; position: absolute; right: 0; bottom: 4px; left: 0; height: 2px; border-radius: 999px; background: linear-gradient(90deg, #c8a7ff, #f2a1d4, #ffd09c); }
.desktop-clineflow, .desktop-clineflow:visited, .desktop-clineflow:hover, .desktop-clineflow:focus-visible { color: var(--cyan); }
.desktop-clineflow { font-weight: 600; white-space: nowrap; }
.desktop-clineflow span { margin-left: 4px; }
.cinekit-nav-link { display: inline-flex; align-items: center; justify-content: center; gap: 7px; font-weight: 600; white-space: nowrap; }
.cinekit-nav-link img { display: block; width: 20px; height: 20px; object-fit: contain; flex-shrink: 0; }
.site-nav .cinekit-nav-link { color: var(--paper); }
.cinekit-home { padding: clamp(48px, 7vw, 96px) 24px; background: radial-gradient(ellipse at 15% 0, rgba(164, 46, 255, .16), transparent 55%), radial-gradient(ellipse at 90% 100%, rgba(0, 188, 255, .10), transparent 55%), #0d0b1b; border-block: 1px solid var(--line); }
.cinekit-home-inner { max-width: 1224px; margin: auto; }
.cinekit-home-heading { display: grid; grid-template-columns: 1.1fr 1fr; gap: clamp(24px, 5vw, 80px); align-items: end; margin-bottom: 36px; }
.cinekit-home-brand { display: inline-flex; align-items: center; gap: 12px; font-size: 1.2rem; font-weight: 600; color: var(--paper); margin-bottom: 24px; }
.cinekit-home-brand img { width: 44px; height: 44px; object-fit: contain; }
.cinekit-home .signal-eyebrow { margin-bottom: 16px; color: #c8a7ff; }
.cinekit-home h2 { font: 500 clamp(2.7rem, 6vw, 5.5rem)/1.02 var(--font-sans); letter-spacing: -.05em; color: var(--paper); margin: 0; }
.cinekit-home-copy p { font-size: clamp(1rem, 1.7vw, 1.25rem); line-height: 1.6; color: var(--paper); }
.cinekit-home-copy .cinekit-home-caption { color: var(--muted); font-size: .95rem; }
.cinekit-home-actions { display: flex; flex-wrap: wrap; align-items: center; gap: 18px 24px; margin-top: 24px; }
.cinekit-home .video-frame { border: 1px solid rgba(200, 167, 255, .24); border-radius: 12px; overflow: hidden; box-shadow: 0 24px 70px rgba(0, 0, 0, .3); }
@media (max-width: 800px) { .cinekit-home-heading { grid-template-columns: 1fr; } .cinekit-home-brand { margin-bottom: 20px; } }
.site-nav .header-book {  border-radius: 4px; padding: 11px 17px; color: var(--paper); }
.header-book span { margin-left: 16px; }
.menu-toggle, .menu-close {  background: var(--surface); color: var(--paper); padding: 11px 14px; min-height: 44px; border-radius: 4px; }
.menu-toggle { display: none; }
.signal-menu { position: fixed; inset: 0; width: 100%; max-width: 100%; max-height: 100dvh; height: 100dvh; margin: 0;  padding: 24px; color: var(--paper); background: var(--ink); overflow-y: auto; }
.signal-menu::backdrop { background: #070a0e; }
.menu-heading { display: flex; align-items: center; justify-content: space-between; gap: 20px; margin-bottom: 32px; }
.menu-heading h2 { font-size: 2rem; }
.signal-menu nav { display: grid; grid-template-columns: 1fr 1fr; gap: 8px; margin-bottom: 24px; }
.signal-menu nav a { font-size: .875rem; letter-spacing: .04em; color: #c8d1d9; padding: 16px 8px;  min-height: 48px; }
.signal-menu nav a.is-current { color: var(--paper); background: linear-gradient(105deg, rgba(200, 167, 255, .20), rgba(242, 161, 212, .12)); border-radius: 8px; box-shadow: inset 0 0 0 1px rgba(242, 161, 212, .22); }
.mobile-menu-actions { display: grid; gap: 12px; }
.signal-menu .mobile-menu-actions .signal-button { width: 100%; }
.signal-menu .mobile-menu-actions .mobile-clineflow { background: #00d4ff; color: #071015; box-shadow: 0 12px 30px rgba(0, 212, 255, .18); }
.signal-menu .mobile-menu-actions .mobile-clineflow:hover { background: #7de7ff; color: #071015; box-shadow: 0 16px 38px rgba(0, 212, 255, .24); }
.signal-menu .mobile-menu-actions .cinekit-nav-link { background: #090812; color: #fff; border: 1px solid rgba(255, 255, 255, .14); box-shadow: none; }
.signal-menu .mobile-menu-actions .cinekit-nav-link:hover { background: #151222; color: #fff; box-shadow: none; }
.noscript-nav { padding: 16px; display: flex; flex-wrap: wrap; gap: 16px; }
.signal-hero { isolation: isolate; position: relative; overflow: clip; background: radial-gradient(ellipse at 82% 35%, #123044 0%, transparent 49%), var(--ink); }
.signal-hero-inner { max-width: 1320px; margin: auto; padding: 88px 48px 76px; display: grid; grid-template-columns: 1.22fr 1fr; gap: 72px; align-items: center; }
.signal-eyebrow { font-size: .75rem; letter-spacing: .16em; color: var(--cyan); font-weight: 600; margin: 0 0 28px; display: flex; align-items: center; gap: 12px; }
.signal-copy .signal-eyebrow { max-width: 560px; line-height: 1.45; }
.signal-eyebrow > span { width: 6px; height: 6px; background: var(--cyan); display: inline-block; }
.signal-copy h1 { font-family: 'Playfair Display', Georgia, serif; font-weight: 400; font-size: clamp(3.4rem, 6.5vw, 6rem); line-height: 1.05; letter-spacing: -.055em; margin: 0 0 32px; }
.signal-copy h1 em, .work-intro h1 em, .contact-callout h2 em { font-weight: 400; color: var(--cyan); }
.signal-position { font-size: clamp(1.4rem, 2.25vw, 2rem); line-height: 1.35; letter-spacing: -.03em; margin-bottom: 20px; }
.signal-position span { color: var(--cyan); }
.signal-summary { font-size: 1rem; color: #acbac6; line-height: 1.85; max-width: 480px; }
.signal-actions { display: flex; align-items: center; flex-wrap: wrap; gap: 20px 24px; margin-top: 30px; }
.signal-actions.signal-ai-intro { flex-direction: column; align-items: flex-start; gap: 14px; }
.signal-ai-intro p { margin: 0; color: var(--paper); font-size: 1.125rem; font-weight: 500; }
.signal-ai-intro .innovation-badge { display: inline-flex; align-items: center; padding: 8px 14px; border: 1px solid rgba(200, 167, 255, .55); border-radius: 999px; font-size: .875rem; line-height: 1.4; color: var(--paper); }
.signal-ai-intro .google-ai-button { gap: 12px; }
.google-ai-button img { display: block; width: 20px; height: 20px; object-fit: contain; }
.google-ai-button > span { margin-left: 8px; }
.signal-button { display: inline-flex; align-items: center; justify-content: center; gap: 24px; min-height: 50px; padding: 14px 22px; background: var(--cyan);  border-radius: 4px; color: #071015; font-size: .875rem; line-height: 1.45; font-weight: 600; transition: background 180ms var(--ease), box-shadow 180ms var(--ease); }
.signal-button:hover { background: #b1f2fc; color: #071015; box-shadow: 0 0 26px #75e1f425; }
.signal-text-link { font-size: .875rem; color: var(--paper); padding: 12px 0; min-height: 44px; }
.signal-text-link span { color: var(--cyan); margin-left: 10px; }
.hero-footnote { color: #91a1b0; font-size: .75rem; margin-top: 20px; }
.portrait-stage { position: relative; perspective: 1000px; width: min(100%, 400px); margin: 0 auto; padding: 30px 20px 0; }
.portrait-window { position: relative;  border-radius: 3px; overflow: hidden; background: #172430; box-shadow: 20px 24px 60px #0008; }
.portrait-window img { display: block; width: 100%; height: auto; aspect-ratio: 4/5; object-fit: cover; object-position: 50% 28%; }
.depth-rig { position: absolute; inset: 0 0 44px; pointer-events: none; transform-style: preserve-3d; transform: rotateX(var(--tilt-x, 0deg)) rotateY(var(--tilt-y, 0deg)); }
.depth-plane { position: absolute; inset: 18px 10px;  border-radius: 3px; }
.plane-back { transform: translateZ(-55px) rotate(-10deg); background: linear-gradient(150deg,#75e1f409,#9e89ff18);  }
.plane-middle { transform: translateZ(-25px) rotate(7deg); background: linear-gradient(120deg,#75e1f418, transparent 60%); }
.plane-front { transform: translateZ(22px) rotate(-3deg);  }
.portrait-stage figcaption { display: flex; flex-direction: column; gap: 7px; margin-top: 22px; padding-left: 12px;  font-size: .75rem; color: var(--muted); }
.portrait-stage figcaption span:first-child { font-size: .75rem; letter-spacing: .15em; color: #e2e8ed; }
.stage-index { position: absolute; right: -14px; top: 28%; writing-mode: vertical-rl; font-size: .75rem; letter-spacing: .2em; color: #97b6c7; }
.hero-baseline { max-width: 1320px; margin: auto;  padding: 22px 48px; display: flex; justify-content: space-between; gap: 24px; font-size: .75rem; letter-spacing: .14em; color: #93a5b3; }
.hero-baseline a { color: var(--cyan); }
.proof-section { max-width: 1224px; margin: auto; padding: 52px 0 0; }
.proof-heading { margin-bottom: 36px; }
.proof-heading .signal-eyebrow { margin-bottom: 14px; }
.proof-heading h2 { margin: 0 0 14px; color: var(--paper); font: 500 clamp(2rem, 4vw, 3.5rem)/1.1 var(--font-sans); letter-spacing: -.04em; }
.proof-heading > p:last-child { max-width: 600px; margin: 0; color: var(--muted); font-size: 1rem; line-height: 1.6; }
.proof-section .stats-row { display: grid; grid-template-columns: repeat(4,1fr); gap: 0; margin: 0; padding: 0; }
.stat-item { text-align: left; padding: 4px 32px; }
.proof-section .stat-item { border-right: 1px solid var(--line); }
.stat-item:first-child { padding-left: 0; }
.proof-section .stat-item:last-child { border-right: 0; }
.stat-item .value { font-size: clamp(2rem,4vw,3.5rem); color: var(--paper); font-weight: 400; letter-spacing: -.04em; line-height: 1.15; }
.stat-item .label { font-size: .75rem; color: var(--muted); letter-spacing: .13em; margin-top: 10px; }
.proof-press { display: flex; gap: 40px; align-items: center; padding: 38px 0; margin-top: 38px;   }
.proof-press > a { flex-shrink: 0; font-size: .75rem; letter-spacing: .1em; }
.proof-logos { display: flex; justify-content: space-between; align-items: center; gap: 24px; flex: 1; flex-wrap: wrap; }
.proof-logos .press-logo-item { flex: 0 1 100px; padding: 0; }
.proof-logos .press-logo-item img { width: 100%; height: 30px; object-fit: contain; filter: grayscale(1) brightness(1.6); opacity: .7; }
.selected-work-gateway { background: var(--ink); padding: 80px 48px; }
.selected-work-gateway-inner { max-width: 1224px; margin: auto; }
.selected-work-gateway h2 { text-align: left; font-size: clamp(2rem,3vw,3rem); font-weight: 400; margin-bottom: 28px; }
.selected-work-gateway .eyebrow { display: block; text-align: left; font-size: .75rem; }
.selected-work-grid { display: grid; grid-template-columns: repeat(3,minmax(0,1fr)); gap: 12px; }
.selected-work-link { background: var(--surface);  border-radius: 4px; padding: 24px; min-height: 88px; font-size: 1rem; color: var(--paper); }
.selected-work-link:hover { transform: none; background: #14232e;  }
.selected-work-link { display: grid; grid-template-columns: 26px minmax(0, 1fr) 18px; gap: 14px; }
.selected-work-link .sparks-icon { display: block; width: 26px; height: 26px; fill: currentColor; color: #8fbed0; }
.selected-work-link .sparks-label { min-width: 0; text-align: left; color: inherit; font-size: inherit; line-height: 1.45; }
.selected-work-link .sparks-arrow { text-align: right; }
.selected-work-link--ai .sparks-icon { color: #69e4ff; }
@media (max-width: 600px) {
  .selected-work-topic-heading { flex-direction: column; align-items: flex-start; gap: 8px; }
}
@media (max-width: 420px) {
  .selected-work-link { padding: 20px 16px; grid-template-columns: 24px minmax(0, 1fr) 16px; gap: 10px; }
  .selected-work-link .sparks-icon { width: 24px; height: 24px; }
}

.selected-work-topic-group + .selected-work-topic-group { margin-top: 32px; }
.selected-work-grid--pair { grid-template-columns: repeat(2, minmax(0, 1fr)); }
@media (max-width: 700px) { .selected-work-grid--pair { grid-template-columns: minmax(0, 1fr); } }
.selected-work-topic-heading { display: flex; align-items: baseline; justify-content: space-between; gap: 20px; margin: 0 0 12px; text-align: left; }
.selected-work-topic-heading p { margin: 0; color: var(--paper); font-size: .7rem; font-weight: 700; letter-spacing: .18em; }
.selected-work-topic-heading span { color: var(--muted); font-size: .78rem; }
.selected-work-topic-group--ai { padding: 20px; background: linear-gradient(115deg, rgba(0, 194, 255, .1), rgba(98, 214, 240, .025) 58%, transparent); border-radius: 8px; }
.selected-work-topic-group--ai .selected-work-topic-heading { margin-bottom: 16px; }
.selected-work-topic-group--ai .selected-work-topic-heading p, .selected-work-link--ai span { color: #69e4ff; }
.selected-work-link--ai { background: rgba(12, 36, 47, .86); box-shadow: inset 0 1px 0 rgba(128, 233, 255, .12); }
.selected-work-link--ai:hover, .selected-work-link--ai:focus-visible { background: rgba(18, 57, 72, .98); }
.project-card { grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); grid-template-areas: "media copy"; align-items: center; column-gap: clamp(32px, 5vw, 64px); row-gap: 28px; isolation: isolate; }
.project-card:nth-of-type(even) { grid-template-areas: "copy media"; direction: ltr; }
.project-card > .card-video { grid-area: media; min-width: 0; width: 100%; }
.project-card > .card-content { grid-area: copy; min-width: 0; position: relative; z-index: 1; }
.project-card-image-wrap { aspect-ratio: 16 / 9; background: #081019; }
.project-card-image { display: block; width: 100%; height: 100%; object-fit: cover; }
.project-card-art { display: grid; place-items: center; min-height: 100%; aspect-ratio: 16 / 9; overflow: hidden; background: radial-gradient(circle at 70% 22%, rgba(120, 229, 255, .3), transparent 28%), linear-gradient(135deg, #062734, #0c111c 58%, #24183a); box-shadow: 0 20px 60px rgba(0, 212, 255, .15); }
.project-card-art span { color: var(--paper); font-family: Inter, sans-serif; font-size: clamp(2rem, 5vw, 4.25rem); font-weight: 700; letter-spacing: -.08em; line-height: .76; text-align: center; text-shadow: 0 0 34px rgba(116, 228, 255, .35); }
@media (max-width: 700px) {
  .project-card, .project-card:nth-of-type(even) { grid-template-columns: minmax(0, 1fr); grid-template-areas: "media" "copy"; gap: 0; }
  .project-card > .card-content { padding: 24px; }
}
/* Research chapter shares the Sparks column rhythm and quiet editorial surfaces. */
.paper-chapter { padding: 80px 48px; background: var(--ink); }
.paper-inner { max-width: 1224px; margin: 0 auto; display: grid; grid-template-columns: minmax(0, 1.12fr) minmax(0, .88fr); gap: 48px clamp(32px, 6vw, 80px); align-items: center; }
.paper-copy, .paper-topics { min-width: 0; }
.paper-copy .eyebrow, .paper-topics .eyebrow { display: block; margin-bottom: 16px; }
.paper-copy h2 { margin: 0 0 24px; font-size: clamp(2rem, 3.5vw, 3.3rem); font-weight: 400; line-height: 1.15; }
.paper-subtitle { color: #c9d8e2; font-size: 1.08rem; margin-bottom: 18px; }
.paper-description { color: var(--muted); line-height: 1.75; margin-bottom: 24px; }
.paper-topics { padding: clamp(24px, 3vw, 40px); background: linear-gradient(135deg, #141c2a, #0d151d); border-radius: 4px; }
.paper-topics .eyebrow { color: #b7a9e5; font-size: .7rem; }
.paper-topics h3 { font-size: 1.25rem; font-weight: 500; margin-bottom: 24px; }
.paper-topics ol { list-style: none; padding: 0; margin: 0; display: grid; gap: 18px; }
.paper-topics li { display: grid; grid-template-columns: 24px minmax(0, 1fr); gap: 16px; color: #c9d8e2; font-size: .9rem; line-height: 1.6; }
.paper-topics li span { color: var(--cyan); font-size: .72rem; padding-top: 3px; font-variant-numeric: tabular-nums; }
.paper-perspective { grid-column: 1 / -1; max-width: 880px; padding-top: 8px; }
.paper-perspective blockquote { font-family: 'Playfair Display', Georgia, serif; font-size: clamp(1.25rem, 2vw, 1.65rem); color: #c9d8e2; line-height: 1.55; }
.paper-perspective p { margin-top: 16px; color: var(--muted); font-size: .85rem; }
@media (max-width: 700px) {
  .paper-chapter { padding: 56px 24px; }
  .paper-inner { grid-template-columns: minmax(0, 1fr); gap: 32px; }
}
/* Reusable bridges between homepage chapters and their Sparks counterparts. */
.ai-sparks-callout, .ios-sparks-callout, .writing-sparks-callout { padding: 0 48px 64px; background: var(--ink); }
.ai-sparks-callout-inner, .ios-sparks-callout-inner, .writing-sparks-callout-inner { max-width: 1224px; margin: 0 auto; padding: clamp(24px, 4vw, 48px); background: linear-gradient(115deg, #10232c, #0d151d 75%); border-radius: 4px; }
.ai-sparks-callout h2, .ios-sparks-callout h2, .writing-sparks-callout h2 { margin: 0 0 16px; font-size: clamp(1.6rem, 2.6vw, 2.3rem); font-weight: 400; line-height: 1.2; }
.sparks-callout-title { display: flex; align-items: center; gap: .55em; }
.sparks-callout-icon { display: inline-grid; place-items: center; width: 1.35em; height: 1.35em; flex: 0 0 auto; color: var(--cyan); background: rgba(0, 212, 255, .09); border-radius: .18em; }
.sparks-callout-icon .sparks-icon { display: block; width: .8em; height: .8em; fill: currentColor; }
.ai-sparks-callout p, .ios-sparks-callout p, .writing-sparks-callout p { max-width: 760px; margin: 0 0 20px; color: var(--muted); line-height: 1.75; }
.ai-sparks-callout .home-tooling-link, .ios-sparks-callout .home-tooling-link, .writing-sparks-callout .home-tooling-link { max-width: 100%; }
@media (max-width: 700px) { .ai-sparks-callout, .ios-sparks-callout, .writing-sparks-callout { padding: 0 24px 40px; } }
.home-tooling-showcase { padding: 80px 48px; background: #080e14; }
.technical-writing { padding: 80px 48px; background: #080d12; }
.technical-writing .home-tooling-heading { max-width: 760px; }
.writing-article .home-tooling-copy h3 { font-size: clamp(1.35rem, 2vw, 1.85rem); line-height: 1.3; letter-spacing: -.025em; margin-bottom: 18px; }
.writing-article h3 a { color: inherit; }
.writing-article h3 a:hover { color: var(--cyan); }
.writing-article .home-tooling-link { margin-top: 18px; }
.writing-article .home-tooling-visual { display: block; width: 100%; max-width: 560px; justify-self: center; }
.writing-article .home-tooling-visual img { object-fit: contain; }

.home-tooling-inner { max-width: 1224px; margin: 0 auto; }
.home-tooling-heading { max-width: 650px; margin: 0 0 48px; }
.home-tooling-heading .eyebrow { display: block; margin-bottom: 16px; }
.home-tooling-heading h2 { margin: 0 0 18px; color: var(--paper); font-size: clamp(2rem, 3.5vw, 3.3rem); font-weight: 400; line-height: 1.15; }
.home-tooling-heading h2 em { color: var(--cyan); font-weight: 400; }
.home-tooling-heading > p { margin: 0; color: var(--muted); font-size: 1.05rem; line-height: 1.7; }
.home-tooling-project { display: grid; grid-template-columns: minmax(0, .88fr) minmax(0, 1.12fr); grid-template-areas: "copy visual"; align-items: center; gap: clamp(32px, 6vw, 80px); padding: 40px 0; }
.home-tooling-project + .home-tooling-project { margin-top: 16px; }
.home-tooling-project--reverse { grid-template-areas: "visual copy"; }
.home-tooling-copy { grid-area: copy; min-width: 0; }
.home-tooling-eyebrow { display: block; margin-bottom: 16px; color: var(--cyan); font-size: .72rem; font-weight: 600; letter-spacing: .15em; text-transform: uppercase; }
.home-tooling-copy h3 { margin: 0 0 8px; color: var(--paper); font-family: Inter, sans-serif; font-size: clamp(1.8rem, 3vw, 2.7rem); font-weight: 500; letter-spacing: -.04em; }
.home-tooling-subtitle { margin: 0 0 18px; color: #c9d8e2; font-size: 1.08rem; }
.home-tooling-description { margin: 0; color: var(--muted); line-height: 1.75; }
.home-tooling-highlights { display: flex; flex-wrap: wrap; gap: 8px 20px; margin: 24px 0; padding: 0; list-style: none; color: #b9cbd8; font-size: .82rem; }
.home-tooling-highlights li::before { content: '•'; margin-right: 8px; color: var(--cyan); }
.home-tooling-link { display: inline-flex; align-items: center; gap: 12px; min-height: 44px; color: var(--cyan); font-size: .9rem; font-weight: 600; }
.home-tooling-link span { font-size: 1.05rem; }
.home-tooling-visual { grid-area: visual; overflow: hidden; background: #09131d; border-radius: 4px; box-shadow: 14px 20px 42px #0005; }
.home-tooling-visual img { display: block; width: 100%; height: auto; aspect-ratio: 16 / 9; object-fit: cover; }
.writing-article { grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); gap: clamp(28px, 5vw, 64px); }

@media (max-width: 700px) {
  .home-tooling-showcase, .technical-writing { padding: 56px 24px; }
  .home-tooling-heading { margin-bottom: 28px; }
  .home-tooling-project, .home-tooling-project--reverse { grid-template-columns: minmax(0, 1fr); grid-template-areas: "visual" "copy"; gap: 24px; padding: 32px 0; }
}
/* Product chapters: stable media with dimensional frames and generous typography. */
.clineflow-installer, .meme-arcade-callout, .wwdc14-feature, .citations-section, .professional-profile, .bio-section, .waken-callout { background: var(--ink);  }
.clineflow-installer { padding: 80px 48px; }
.clineflow-installer-shell { max-width: 1224px; margin: auto; display: grid; grid-template-columns: minmax(0, 1fr); gap: 48px; align-items: center; overflow: visible;  background: transparent; box-shadow: none; }
.clineflow-installer-hero { order: 0; margin: 0; position: relative;  border-radius: 4px; box-shadow: 12px 18px 38px #0006; }
.clineflow-installer-hero img { width: 100%; height: auto; display: block; }
.clineflow-installer-inner { order: 1; padding: 0; text-align: left; min-width: 0; max-width: 900px; margin-inline: auto; }
.clineflow-installer-inner h3 { font-size: clamp(2rem,3.1vw,3rem); line-height: 1.2; letter-spacing: -.025em; margin: 20px 0 28px; }
.clineflow-installer-inner h3 span { color: var(--cyan); }
.clineflow-wordmark { font-size: .875rem; letter-spacing: .12em; text-transform: uppercase; }
.clineflow-installer-panel { padding: 22px; background: #0e1720;  border-radius: 4px; text-align: left; }
.clineflow-prompt-wrap { display: flex; flex-wrap: wrap; gap: 16px; }
.clineflow-prompt-wrap code { flex-basis: 100%; min-width: 0; overflow-wrap: anywhere; white-space: normal; font-size: .875rem; }
.clineflow-copy-button { position: static; min-height: 44px; transform: none; }
.copy-status { color: var(--cyan); font-size: .875rem; align-self: center; }
.clineflow-support { grid-column: 1 / -1; order: 3; width: 100%; text-align: center; }
.clineflow-agent-compatibility { width: 100%; max-width: 420px; margin: 24px auto; text-align: center; }
.clineflow-agent-compatibility figcaption { font-size: .75rem; }
.clineflow-masterclass { margin: 20px auto 0; padding: 0; text-align: center; }
.clineflow-masterclass p, .clineflow-masterclass-divider { display: none; }
.clineflow-masterclass-cta { font-size: 1rem; padding: 12px 0; background: transparent; box-shadow: none;  color: var(--cyan); }
.section, .wwdc14-feature, .citations-section, .professional-profile, .bio-section, .waken-callout { padding: 80px 48px; }
.section-header { max-width: 1224px; margin: 0 auto 44px; text-align: left; position: relative; padding: 0; }
.section-header::before { content: ''; display: block; width: 48px; height: 2px; background: var(--cyan); margin-bottom: 26px; transform-origin: left; }
.section-header h2, .wwdc14-copy h2, .citations-intro h3, .professional-profile-copy :is(h1, h2), .bio-headline { font-size: clamp(2rem,3.5vw,3.3rem); font-weight: 400; line-height: 1.2; }
.section-header .lead { font-size: 1.1rem; color: var(--muted); max-width: 620px; }
.eyebrow { color: var(--cyan); font-size: .75rem; }
.impact-card, .project-card {  background: #0c1117; border-radius: 5px; box-shadow: none; margin: 0 auto 40px; max-width: 1224px; overflow: visible; position: relative; }
.impact-card .card-video, .project-card .card-video { position: relative;  border-radius: 3px; overflow: hidden; box-shadow: 8px 14px 28px #0005; }
.impact-card:hover, .project-card:hover { transform: none; box-shadow: none; }
.card-content { min-width: 0; }
.card-content h3 { font-weight: 400; }
.card-content .highlight { white-space: normal; background: #14212c; color: #a9e8f3;  border-radius: 3px; box-shadow: none; }
.company-press-quote { background: transparent;  }
.impact-labels { display: flex; flex-wrap: wrap; align-items: center; gap: 10px; }
.impact-exit { color: var(--cyan); font-size: .72rem; font-weight: 600; letter-spacing: .12em; text-transform: uppercase; }
.impact-coverage { display: flex; flex-wrap: wrap; gap: 12px 20px; margin-top: 20px; }
.impact-coverage a { color: #a9e8f3; font-size: .875rem; line-height: 1.5; }
.impact-coverage a:hover, .impact-coverage a:focus-visible { color: var(--paper); }
.books-grid, .press-grid, .interviews-grid { max-width: 1224px; margin-left: auto; margin-right: auto; padding: 0; grid-template-columns: repeat(3,minmax(0,1fr)); gap: 24px; }
.books-grid { grid-template-columns: repeat(2,minmax(0,1fr)); }
.book-card, .press-card, .citation-card, .citation-house-card, .interview-card { border-radius: 4px; background: #0e141b;  box-shadow: none; }
.book-card:hover, .press-card:hover, .interview-card:hover { transform: none; box-shadow: none;  }
.featured-book-section { background: transparent;  margin-bottom: 40px; }
.featured-book-cover-link:hover .featured-book-cover, .citations-cover-link:hover .citations-cover { transform: none; }
.featured-book-inner { padding-left: 0; padding-right: 0; }
.bio-headline { max-width: 840px; margin-left: auto; margin-right: auto; }
.quote-section { background: #0b1118; padding: 80px 48px; }
.quote-section blockquote { max-width: 850px; font-size: clamp(1.5rem,2.8vw,2.4rem); }
.professional-profile { border-radius: 0; }
.professional-profile-viewer { min-width: 0; }
.work-intro { position: relative; isolation: isolate; overflow: clip; background: radial-gradient(ellipse at 90% 60%,#123044,transparent 60%); padding: 90px 48px 76px; }
.work-intro-inner { max-width: 1224px; margin: auto; position: relative; z-index: 1; }
.work-intro h1 { font-family: 'Playfair Display',Georgia,serif; font-size: clamp(3.5rem,7vw,6.5rem); line-height: 1.05; font-weight: 400; letter-spacing: -.055em; margin: 0 0 28px; }
.work-intro p:not(.signal-eyebrow) { max-width: 510px; font-size: 1.1rem; color: var(--muted); }
.work-intro-meta { display: flex; gap: 24px; flex-wrap: wrap; margin-top: 36px; color: var(--cyan); font-size: .75rem; letter-spacing: .12em; }
.work-orbit { position: absolute; top: 16%; right: 12%; width: 340px; height: 340px; perspective: 1000px; pointer-events: none; }
.work-orbit span { position: absolute; inset: 0;  background: linear-gradient(130deg,#75e1f409,#9e89ff0d); transform: rotateY(-30deg) rotateX(25deg) rotateZ(-15deg); box-shadow: 0 0 50px #75e1f409; }
.work-orbit span:nth-child(2) { inset: 30px; transform: translateZ(45px) rotateY(-30deg) rotateX(25deg) rotateZ(-15deg);  }
.work-orbit span:nth-child(3) { inset: 60px; transform: translateZ(90px) rotateY(-30deg) rotateX(25deg) rotateZ(-15deg); }
.work-index { max-width: 1224px; padding: 28px 0; margin: auto; display: flex; flex-wrap: wrap; gap: 12px 32px;  }
.work-index a { display: flex; align-items: center; gap: 18px; min-height: 44px; font-size: .875rem; color: #c2cdd5; letter-spacing: 0; padding: 8px 0; text-transform: none; }
.work-index span { color: var(--cyan); }
.signal-footer { background: #0c131b; padding: 80px 48px 28px; text-align: left; }
.contact-callout { max-width: 1224px; margin: auto; display: grid; grid-template-columns: 1.5fr 1fr; gap: 60px; align-items: center; padding-bottom: 64px;  }
.contact-callout h2 { font-size: clamp(2rem,3.4vw,3.4rem); font-weight: 400; line-height: 1.2; margin-bottom: 22px; }
.contact-callout p:not(.signal-eyebrow) { max-width: 540px; color: var(--muted); font-size: 1rem; }
.contact-actions { display: flex; flex-direction: column; align-items: flex-start; gap: 16px; justify-self: end; }
.contact-actions > a:last-child { font-size: .875rem; color: var(--muted); min-height: 44px; display: flex; align-items: center; }
.footer-details { max-width: 1224px; margin: 50px auto; display: grid; grid-template-columns: 2fr 1fr; gap: 80px; }
.footer-details strong { font-size: 1.1rem; }
.footer-details p { text-align: left; font-size: .875rem !important; margin: 16px 0 !important; color: var(--muted) !important; }
.footer-links { display: flex; flex-wrap: wrap; align-content: start; gap: 12px 24px; }
.footer-links a { min-height: 44px; display: inline-flex; align-items: center; color: var(--paper); font-size: .875rem; }
#motion-toggle { display: block; flex-basis: 100%; text-align: left; background: none;   color: var(--cyan); margin-top: 8px; padding: 16px 0; min-height: 44px; font-size: .875rem; }
.signal-footer .copyright { max-width: 1224px; margin: auto; font-size: .75rem; }
/* Decoration responds independently of interactive content. */
.motion-frame { position: relative; isolation: isolate; }
html[data-motion-state="paused"] .is-arriving::after,
html[data-motion-state="paused"] .is-arriving::before,
.motion-offscreen::before, .motion-offscreen::after { animation-play-state: paused; }
html[data-reduced-motion="true"] *, html[data-reduced-motion="true"] *::before, html[data-reduced-motion="true"] *::after { animation: none !important; transition: none !important; scroll-behavior: auto !important; }
html[data-reduced-motion="true"] { scroll-behavior: auto; }
@media (prefers-reduced-motion: reduce) { html { scroll-behavior: auto; } *, *::before, *::after { animation: none !important; transition: none !important; scroll-behavior: auto !important; } }
@media (max-width: 1100px) {
  .site-nav { width: calc(100% - 48px); gap: 20px; }
  .desktop-links { gap: 18px; }
  .site-identity > span:last-child { display: none; }
  .signal-hero-inner { gap: 40px; padding: 64px 36px; }
  .proof-section, .work-index { margin-left: 36px; margin-right: 36px; }
  .work-orbit { right: 4%; width: 280px; height: 280px; }
}
@media (max-width: 920px) {
  .desktop-links { gap: 12px; }
  .site-nav a { font-size: .8rem; }
  .site-nav .header-book { padding-left: 13px; padding-right: 13px; }
  .header-book span { margin-left: 10px; }
}
@media (max-width: 800px) {
  :root { --header-height: 70px; }
  .site-nav { width: calc(100% - 40px); gap: 12px; }
  .site-nav .site-identity { gap: 10px; }
  .site-identity > span:last-child { display: inline; font-size: .75rem; }
  .desktop-links, .site-nav .desktop-clineflow, .site-nav .desktop-cinekit, .site-nav .header-book { display: none; }
  .menu-toggle { display: inline-flex; align-items: center; gap: 12px; font-size: .875rem; }
  .signal-hero-inner { grid-template-columns: 1fr; padding: 48px 24px 40px; gap: 46px; }
  .signal-copy h1 { font-size: clamp(3rem,10.5vw,4.6rem); margin-bottom: 24px; }
  .signal-eyebrow { font-size: .75rem; margin-bottom: 24px; letter-spacing: .13em; }
  .signal-position { font-size: 1.5rem; }
  .signal-summary { font-size: 1rem; max-width: 560px; line-height: 1.75; }
  .signal-actions { gap: 10px 22px; margin-top: 24px; }
  .portrait-stage { width: min(78%,320px); padding-top: 16px; }
  .portrait-window img { aspect-ratio: 4/4.5; }
  .plane-front { display: none; }
  .stage-index { right: -6px; }
  .hero-baseline { padding: 20px 24px; flex-wrap: wrap; font-size: .75rem; gap: 16px; }
  .hero-baseline > span:nth-child(2) { display: none; }
  .proof-section { margin: 0 24px; padding-top: 36px; }
  .proof-section .stats-row { grid-template-columns: repeat(2,1fr); row-gap: 24px; }
  .stat-item, .stat-item:first-child { padding: 4px 16px; }
  .stat-item:nth-child(odd) { padding-left: 0; }
  .proof-section .stat-item:nth-child(even) { border-right: 0; }
  .stat-item .value { font-size: 2.3rem; }
  .stat-item .label { font-size: .75rem; }
  .proof-press { display: block; padding: 28px 0; margin-top: 30px; }
  .proof-logos { display: grid; grid-template-columns: repeat(3,minmax(0,1fr)); margin-top: 24px; gap: 20px; }
  .proof-logos .press-logo-item { min-width: 0; }
  .proof-logos .press-logo-item img { height: 24px; }
  .selected-work-gateway, .section, .wwdc14-feature, .citations-section, .professional-profile, .bio-section, .waken-callout, .clineflow-installer { padding: 56px 24px; }
  .selected-work-grid { grid-template-columns: 1fr; }
  .selected-work-link { min-height: 68px; padding: 18px 20px; }
  .clineflow-installer-shell { grid-template-columns: 1fr; gap: 32px; }
  .clineflow-installer-hero { margin: 0; }
  .clineflow-installer-panel { padding: 18px; }
  .clineflow-installer-inner h3 { font-size: 2rem; }
  .section-header { margin-bottom: 32px; }
  .impact-card, .project-card { margin-bottom: 32px; overflow: hidden; }
  .impact-card .card-content, .project-card .card-content { padding: 24px; }
  .impact-card .card-video, .project-card .card-video { box-shadow: none;  }
  .books-grid, .press-grid, .interviews-grid { grid-template-columns: 1fr; gap: 24px; }
  .featured-book-inner { padding: 24px 0; }
  .work-intro { padding: 56px 24px; }
  .work-intro h1 { font-size: 4rem; }
  .work-intro p:not(.signal-eyebrow) { font-size: 1rem; }
  .work-intro-meta { gap: 16px; font-size: .75rem; }
  .work-orbit { opacity: .25; top: 20px; right: -120px; width: 240px; height: 240px; }
  .work-orbit span:nth-child(3) { display: none; }
  .work-index { margin: 0 24px; gap: 8px 22px; }
  .work-index a { font-size: .875rem; }
  .quote-section { padding: 56px 24px; }
  .signal-footer { padding: 56px 24px 24px; }
  .contact-callout { grid-template-columns: 1fr; gap: 16px; padding-bottom: 40px; }
  .contact-actions { justify-self: start; }
  .footer-details { grid-template-columns: 1fr; gap: 24px; margin: 36px auto; }
}
@media (hover: none), (pointer: coarse) {
  .depth-rig { transform: none; }
  .book-card:hover, .press-card:hover, .featured-book-cover-link:hover .featured-book-cover, .citations-cover-link:hover .citations-cover { transform: none; }
}
'''

SIGNAL_STYLES += r'''
/* Familiar press marquee, with an explicit pause control and static fallback. */
.proof-press { display: block; padding: 24px 0 28px; }
.press-strip-heading { display: flex; align-items: center; justify-content: space-between; gap: 16px; margin-bottom: 14px; }
.press-strip-heading > a { font-size: .75rem; letter-spacing: .12em; }
.press-pause { background: transparent;  color: #a3b0bd; font-size: .75rem; min-height: 44px; padding: 8px 0 8px 16px; }
.proof-marquee { overflow: hidden; padding: 12px 0; mask-image: linear-gradient(90deg,transparent,#000 7%,#000 93%,transparent); }
.proof-track { display: flex; width: max-content; }
.proof-logo-group { display: flex; gap: 52px; align-items: center; padding-right: 52px; }
.proof-logo-group .press-logo-item { width: 132px; flex: 0 0 132px; padding: 0; }
.proof-logo-group .press-logo-item img { width: 132px; height: 45px; object-fit: contain; opacity: .8; filter: grayscale(1) brightness(1.6); }
.proof-marquee.is-live .proof-track { animation: press-drift 44s linear infinite; }
.proof-marquee.is-paused .proof-track { animation-play-state: paused; }
.proof-marquee:not(.is-live) .logo-repeat { display: none; }
.proof-marquee:not(.is-live) { overflow-x: auto; mask-image: none; }
@keyframes press-drift { to { transform: translateX(-50%); } }
html[data-reduced-motion="true"] .proof-marquee { overflow-x: auto; mask-image: none; }
html[data-reduced-motion="true"] .logo-repeat { display: none; }
/* A single stable app viewer; all slides remain available without JavaScript. */
.meme-carousel { width: min(100%,350px); margin: 40px auto 0; }
.meme-carousel .meme-arcade-gallery { display: grid; grid-template-columns: 1fr; gap: 28px; margin: 0; }
.meme-carousel.is-carousel-live .meme-arcade-gallery { display: grid; grid-template-columns: 1fr; align-items: start; }
.meme-carousel .meme-arcade-screen-card { min-width: 0; }
.meme-carousel .meme-arcade-screen-card img { width: min(100%,300px); height: auto; aspect-ratio: 416/900; object-fit: contain; background: #090615; }
.meme-carousel figcaption { min-height: 2.7em; font-size: .95rem; }
.carousel-controls { display: flex; gap: 10px; align-items: center; justify-content: center; padding: 0 0 22px; }
.carousel-controls button { min-height: 44px; min-width: 44px;  background: #171322; color: #ece4ff; border-radius: 4px; padding: 10px 12px; }
.carousel-position { font-size: .875rem; color: #c4bcd4; min-width: 42px; }
.carousel-status { min-height: 1.5em; color: #c4bcd4; font-size: .75rem; }
@media (max-width:800px) {
  .proof-logo-group { gap: 32px; padding-right: 32px; }
  .proof-logo-group .press-logo-item { width: 110px; flex-basis: 110px; }
  .proof-logo-group .press-logo-item img { width: 110px; height: 36px; }
  .meme-carousel { width: min(100%,290px); }
}
'''

SIGNAL_STYLES += r'''
/* App showcase: an editorial left column and one compact device on the right. */
.meme-arcade-callout { padding: 80px 48px; background: radial-gradient(ellipse at 78% 55%,#261a3b,transparent 55%),var(--ink); }
.meme-arcade-inner { max-width: 1224px; display: grid; grid-template-columns: 1.2fr 1fr; gap: 80px; align-items: center; text-align: left; }
.meme-arcade-icon { width: 96px; margin: 0 0 22px; filter: drop-shadow(0 0 24px #a975fa35); }
.meme-arcade-badge { display: block; padding: 0;  background: none; border-radius: 0; font-size: .75rem; letter-spacing: .15em; margin-bottom: 20px; }
.meme-arcade-callout h3 { font-size: clamp(2.3rem,4vw,3.5rem); line-height: 1.12; margin: 0 0 24px; }
.meme-arcade-description { font-size: 1rem; margin: 0 0 28px; max-width: 510px; }
.meme-arcade-cta { padding: 14px 22px; border-radius: 4px; font-size: .875rem; box-shadow: none; background: #d3b0ff; font-weight: 600; }
.meme-arcade-cta:hover, .meme-arcade-cta:focus-visible { transform: none; box-shadow: 0 0 24px #c59cfa22; }
.meme-carousel { width: min(100%,320px); margin: 0 auto; display: flex; flex-direction: column; text-align: center; }
.meme-carousel .meme-arcade-gallery { order: 0; }
.meme-carousel .meme-arcade-screen-card img { width: min(100%,280px); box-shadow: 15px 18px 50px #0008;  }
.meme-carousel figcaption { margin-top: 20px; min-height: 1.6em; font-size: .875rem; font-weight: 400; color: #b9accc; }
.carousel-controls { order: 1; padding: 8px 0 0; gap: 0; justify-content: center; }
.carousel-controls button {  padding: 10px; background: transparent; color: #b9accc; }
.carousel-controls button:hover { color: #e5d2ff; background: #cda5ff0a; }
.carousel-controls .carousel-pause { order: 4; font-size: .75rem; margin-left: 8px; min-width: 52px; }
.carousel-dots { display: flex; align-items: center; }
.carousel-dot { display: grid; place-items: center; }
.carousel-dot span { display: block; width: 5px; height: 5px; border-radius: 50%; background: #655d73; }
.carousel-dot[aria-current="true"] span { width: 16px; border-radius: 5px; background: #cfabff; }
.carousel-position { order: 2; font-size: .75rem; color: #8e849f; margin-top: 4px; }
.carousel-status { position: absolute; width: 1px; height: 1px; overflow: hidden; clip-path: inset(50%); }
.proof-logo-group { gap: 52px; padding-right: 52px; }
.proof-logo-group .press-logo-item { width: 220px; flex-basis: 220px; }
.proof-logo-group .press-logo-item img { width: 220px; height: auto; opacity: .85; filter: brightness(1.3); }
.professional-profile-controls button { width: 44px; height: 44px; }
.professional-profile-toolbar { flex-wrap: wrap; }
@media (max-width:800px) {
  .meme-arcade-callout { padding: 56px 24px; }
  .meme-arcade-inner { grid-template-columns: 1fr; gap: 40px; }
  .meme-arcade-icon { width: 80px; }
  .meme-arcade-callout h3 { font-size: 2.4rem; }
  .meme-carousel { width: min(100%,290px); }
  .meme-carousel .meme-arcade-screen-card img { width: min(100% - 16px,260px); }
  .carousel-controls button { padding: 8px; }
  .carousel-controls .carousel-pause { margin-left: 0; }
  .proof-logo-group .press-logo-item { width: 160px; flex-basis: 160px; }
  .proof-logo-group .press-logo-item img { width: 160px; height: auto; }
}
'''

SIGNAL_STYLES += r'''
/* Meme Arcade keeps its own product typography and iOS-style icon treatment. */
#memearcade, #memearcade h3, #memearcade button { font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif; }
#memearcade h3 { font-weight: 600; letter-spacing: -.045em; line-height: 1.12; }
.meme-app-icon { width: 104px; aspect-ratio: 1; padding: 12px; border-radius: 24px; background: linear-gradient(145deg,#36115b,#18092e 65%,#102537);  box-shadow: 0 12px 30px #0006; margin-bottom: 28px; overflow: hidden; }
.meme-app-icon .meme-arcade-icon { width: 100%; height: auto; margin: 0; filter: none; }
@media (max-width:800px) { .meme-app-icon { width: 88px; border-radius: 21px; padding: 10px; margin-bottom: 24px; } }
'''

SIGNAL_STYLES += r'''
/* Provider dimensions reserve square, 4:3, and widescreen players without crops. */
.video-frame { position: relative; width: 100%; aspect-ratio: var(--video-ratio); background: #070b10; overflow: hidden; border-radius: 3px; }
.video-frame--square-preview { aspect-ratio: 1 / 1; }
main .video-frame iframe { position: absolute; inset: 0; display: block; width: 100%; height: 100%; aspect-ratio: auto;  border-radius: 0; box-shadow: none; }
.impact-card .card-video, .project-card .card-video, .innovation-card .card-video { align-self: center; height: auto; }
.waken-video-container { padding-top: 0; }
.filmography .film-grid { grid-template-columns: repeat(2,minmax(0,1fr)); }
@media (max-width:800px) { .filmography .film-grid { grid-template-columns: 1fr; padding: 0; } }
'''

SIGNAL_STYLES += r'''
/* Intrinsic sizing stays robust when visitors enlarge text. */
html { scroll-padding-top: calc(var(--header-clearance, var(--header-height)) + 24px); }
main *, .signal-footer * { min-width: 0; }
.site-identity { min-width: 0; }
.site-nav { min-width: 0; }
.site-nav .site-identity { flex-shrink: 1; }
.identity-mark { flex-shrink: 0; }
.menu-toggle { flex-shrink: 0; }
.signal-copy, .citations-inner > *, .featured-book-inner > *, .meme-arcade-inner > * { min-width: 0; }
.signal-actions > a, .meme-arcade-cta, .citations-cta, .featured-book-cta, .professional-profile-download { max-width: 100%; white-space: normal; overflow-wrap: anywhere; }
.carousel-controls { flex-wrap: wrap; }
@media (max-width:800px) {
  .signal-hero-inner, .meme-arcade-inner, .citations-inner, .featured-book-inner, .professional-profile-inner { grid-template-columns: minmax(0,1fr); }
  .site-nav .site-identity > span:last-child { overflow-wrap: anywhere; }
}
'''

SIGNAL_STYLES += r'''
/* Each chapter and card has scroll-linked depth, independently of its content. */
.has-scroll-depth { position: relative; isolation: isolate; }
.scroll-depth-layer { position: absolute; inset: 24px 2%; z-index: -1; pointer-events: none; border-radius: 24px; background: radial-gradient(ellipse at 92% var(--scroll-depth-light,38%),rgba(117,225,244,.09),transparent 65%),radial-gradient(ellipse at 12% 75%,rgba(158,137,255,.035),transparent 65%); transform: translate3d(0,var(--scroll-depth-y,0px),0); }
/* Edge-positioned light must fade out before its decorative box ends. */
.scroll-depth-layer { -webkit-mask-image: radial-gradient(ellipse closest-side, #000 35%, transparent 100%); mask-image: radial-gradient(ellipse closest-side, #000 35%, transparent 100%); }
html[data-motion-quality="calm"] .scroll-depth-layer { background: none; }
.section-header { translate: 0 calc(var(--scroll-depth-y,0px) * .35); }
.depth-rig, .work-orbit { translate: 0 var(--scroll-depth-y,0px); }
#memearcade .scroll-depth-layer { background: radial-gradient(ellipse at 85% var(--scroll-depth-light,38%),rgba(197,145,255,.12),transparent 55%); }
html[data-reduced-motion="true"] .scroll-depth-layer { transform: none; }
html[data-reduced-motion="true"] :is(.section-header,.depth-rig,.work-orbit) { translate: none; }
@media (max-width:800px), (hover:none), (pointer:coarse), (prefers-reduced-motion:reduce) {
  .scroll-depth-layer { transform: none; opacity: .5; }
  .section-header, .depth-rig, .work-orbit { translate: none; }
}
'''

SIGNAL_STYLES += r'''
/* Separation comes from space and tonal surfaces, without outlined boxes. */
*::before, *::after { border: 0; }
.site-nav .header-book, .btn-outline { background: #14212b; }
.site-nav .header-book:hover, .btn-outline:hover { background: #1d303d; }
.section-header::before { display: none; }
.portrait-stage figcaption { padding-left: 0; }
.plane-front { background: linear-gradient(145deg,#75e1f407,transparent 65%); }
.work-orbit span { background: linear-gradient(130deg,#75e1f41c,#9e89ff0a); }
'''

SIGNAL_STYLES += r'''
/* Row-specific light choreography. Only decorative paint moves around media. */
.scene-row { position: relative; isolation: isolate; }
.scene-row::after, .motion-frame::after {
  content: ''; position: absolute; inset: 6% 8%; z-index: -1;
  pointer-events: none; opacity: 0;
  background: radial-gradient(ellipse at 65% 45%,rgba(var(--scene-color,117,225,244),.19),transparent 72%);
  -webkit-mask-image: radial-gradient(ellipse closest-side,#000 25%,transparent 100%);
  mask-image: radial-gradient(ellipse closest-side,#000 25%,transparent 100%);
  transform-origin: center;
}
.scene-row.is-arriving::after, .motion-frame.is-arriving::after {
  animation: var(--scene-animation,scene-bloom) var(--scene-duration,800ms) cubic-bezier(.22,.61,.36,1) var(--entrance-delay,0ms) 1 both;
}
.scene-row[data-scene="memory-flow"]::after,
.scene-row[data-scene="masthead"]::after,
.scene-row[data-scene="abstract-reveal"]::after {
  background: linear-gradient(110deg,transparent 20%,rgba(var(--scene-color),.17) 48%,transparent 73%);
}
.scene-row[data-scene="arcade-pop"]::after,
.scene-row[data-scene="spatial-open"]::after {
  background: conic-gradient(from 225deg at 70% 50%,transparent,rgba(var(--scene-color),.18),transparent 50%,rgba(var(--scene-color),.09),transparent);
}
.scene-row[data-scene="reference-stack"]::after,
.scene-row[data-scene="momentum"]::after {
  background: linear-gradient(0deg,transparent 5%,rgba(var(--scene-color),.09) 28%,transparent 32%,rgba(var(--scene-color),.14) 52%,transparent 58%,rgba(var(--scene-color),.07) 78%,transparent);
}
.scene-row[data-scene="page-turn"]::after,
.scene-row[data-scene="reading-light"]::after,
.scene-row[data-scene="reading-flow"]::after,
.scene-row[data-scene="product-unfold"]::after {
  background: linear-gradient(105deg,transparent 25%,rgba(var(--scene-color),.12) 47%,rgba(var(--scene-color),.03) 58%,transparent 80%);
}
@keyframes scene-bloom {
  0% { opacity:0; transform:scale(.8); }
  40% { opacity:.9; transform:scale(.98); }
  70% { opacity:.5; transform:scale(1.02); }
  100% { opacity:0; transform:scale(1.06); }
}
@keyframes scene-rise {
  0% { opacity:0; transform:translateY(28px) scaleY(.6); }
  45% { opacity:.9; }
  100% { opacity:0; transform:translateY(-8px) scaleY(1); }
}
@keyframes scene-sweep {
  0% { opacity:0; transform:translateX(calc(var(--scene-direction,1) * -28px)) scaleX(.7); }
  45% { opacity:1; }
  100% { opacity:0; transform:translateX(calc(var(--scene-direction,1) * 20px)) scaleX(1); }
}
@keyframes scene-scan {
  0% { opacity:0; transform:translateX(-24px) skewX(-6deg) scaleX(.55); }
  45% { opacity:.9; transform:translateX(0) skewX(-2deg) scaleX(.95); }
  75% { opacity:.4; transform:translateX(14px) skewX(0) scaleX(1.02); }
  100% { opacity:0; transform:translateX(24px) skewX(0) scaleX(1.1); }
}
@keyframes scene-prism {
  0% { opacity:0; transform:rotate(-3deg) scale(.86); }
  50% { opacity:.9; transform:rotate(0) scale(.99); }
  75% { opacity:.4; transform:rotate(1deg) scale(1.01); }
  100% { opacity:0; transform:rotate(2deg) scale(1.03); }
}
@keyframes scene-spotlight {
  0% { opacity:0; transform:translateY(-20px) scale(.86); }
  55% { opacity:1; transform:translateY(0) scale(1); }
  100% { opacity:0; transform:translateY(8px) scale(1.05); }
}
@keyframes scene-stack {
  0% { opacity:0; transform:translate(calc(var(--scene-direction,1) * 10px),20px) scaleY(.45); }
  40% { opacity:.95; transform:translateY(5px) scaleY(.8); }
  100% { opacity:0; transform:translateY(-12px) scaleY(1.05); }
}
@keyframes scene-page {
  0% { opacity:0; transform:perspective(1000px) rotateY(calc(var(--scene-direction,1) * -18deg)) translateX(calc(var(--scene-direction,1) * -16px)); }
  45% { opacity:1; }
  100% { opacity:0; transform:perspective(1000px) rotateY(calc(var(--scene-direction,1) * 8deg)) translateX(calc(var(--scene-direction,1) * 16px)); }
}
@keyframes scene-curtain {
  0% { opacity:0; transform:scale(.45,.94); }
  40% { opacity:.9; transform:scale(.88,1); }
  75% { opacity:.4; transform:scale(1.02,1); }
  100% { opacity:0; transform:scaleX(1.05); }
}
@keyframes scene-orbit {
  0% { opacity:0; transform:rotate(-9deg) translate(16px,16px) scale(.8); }
  50% { opacity:1; }
  100% { opacity:0; transform:rotate(9deg) translate(-12px,-8px) scale(1); }
}
.scroll-depth-layer {
  background: radial-gradient(ellipse at 80% var(--scroll-depth-light,38%),rgba(var(--scene-color,117,225,244),.09),transparent 65%),radial-gradient(ellipse at 18% 75%,rgba(var(--scene-color,158,137,255),.04),transparent 65%);
  transform:translate3d(var(--scroll-depth-x,0px),var(--scroll-depth-y,0px),0);
}
@keyframes scene-mobile { 0%,100% { opacity:0; } 45% { opacity:.6; } }
.scene-row.is-arriving.motion-offscreen::after,
.motion-frame.is-arriving.motion-offscreen::after { animation-play-state:paused; }
:is(.scene-row,.motion-frame)[data-entrance-state="complete"]::after { animation:none; opacity:0; }
@media (max-width:800px), (hover:none), (pointer:coarse) {
  .scene-row.is-arriving::after, .motion-frame.is-arriving::after { animation-name:scene-mobile; animation-duration:360ms; transform:none; }
  .scroll-depth-layer { transform:none; }
}
'''


SIGNAL_STYLES += """
/* Shared chapter wayfinding; native anchors also work without JavaScript. */
.section-wayfinding { display: flex; align-items: center; justify-content: space-between; flex-wrap: wrap; gap: 8px 20px; width: 100%; min-width: 0; margin: 0 0 16px; grid-column: 1 / -1; }
.section-wayfinding > :first-child { margin: 0; }
.section-wayfinding .sparks-return { display: inline-flex; align-items: center; justify-content: center; flex: 0 0 auto; gap: 10px; margin-left: auto; min-height: 44px; padding: 0 14px; border: 0; border-radius: 6px; background: #72dff30b; color: #a8c8d2; font-family: Inter, sans-serif; font-size: .78rem; font-weight: 500; line-height: 1.4; letter-spacing: .01em; text-transform: none; text-decoration: none; }
.section-wayfinding .sparks-return:hover { color: var(--cyan); background: #72dff318; }
.section-wayfinding .sparks-return:focus-visible { outline: 2px solid var(--cyan); outline-offset: 4px; }
.sparks-return-arrow { font-size: 1.1rem; line-height: 1; }
#explore-sparks:focus { outline: none; }
@media (max-width: 600px) {
  .section-wayfinding { align-items: flex-start; flex-direction: column; gap: 16px; margin-bottom: 18px; }
  .section-wayfinding .sparks-return { order: -1; margin-left: 0; }
}
"""

SIGNAL_STYLES += r'''
/* AI Native Code-inspired variant: indigo depth, warm light, and a clean sans hierarchy. */
:root {
  --ink: #0a091b;
  --surface: #13132a;
  --line: rgba(210, 208, 245, .16);
  --paper: #f8f7fc;
  --muted: #aaa9c2;
  --cyan: #c8a7ff;
  --blue: #c8a7ff;
  --purple: #f2a1d4;
  --sunset: #ffd09c;
  --font-sans: 'DM Sans', Arial, Helvetica, ui-sans-serif, system-ui, sans-serif;
  --font-display: 'Space Grotesk', Arial, Helvetica, ui-sans-serif, system-ui, sans-serif;
}
body, button, input, textarea, select { font-family: var(--font-sans); }
h1, h2, h3, h4, .identity-mark { font-family: var(--font-display) !important; }
.site-nav { background: rgba(10, 9, 27, .88); border-color: var(--line); }
.site-nav .header-book, .btn-outline { background: rgba(255, 255, 255, .045); }
.site-nav .header-book:hover, .btn-outline:hover { background: rgba(200, 167, 255, .13); }
.signal-hero {
  background:
    radial-gradient(ellipse at 83% 86%, rgba(255, 171, 112, .44), transparent 38%),
    radial-gradient(ellipse at 82% 25%, rgba(176, 91, 213, .38), transparent 42%),
    radial-gradient(ellipse at 35% 28%, rgba(75, 48, 150, .26), transparent 46%),
    var(--ink);
}
.signal-eyebrow, .signal-position span, .signal-copy h1 em, .work-intro h1 em, .contact-callout h2 em { color: var(--cyan); }
.signal-button, .booking-call-cta, .featured-book-cta {
  background: linear-gradient(110deg, #f3b8e7, var(--sunset));
  color: #211227;
  box-shadow: 0 12px 30px rgba(241, 132, 191, .18);
}
.signal-button:hover, .booking-call-cta:hover, .featured-book-cta:hover {
  background: linear-gradient(110deg, #f7c7ed, #ffdbb0);
  box-shadow: 0 16px 38px rgba(255, 166, 111, .24);
}
.selected-work-link { background: rgba(255, 255, 255, .045); }
.selected-work-link:hover { background: rgba(200, 167, 255, .12); }
.selected-work-link--ai { background: linear-gradient(135deg, rgba(113, 86, 191, .25), rgba(240, 134, 190, .12)); }
.ai-sparks-callout-inner, .ios-sparks-callout-inner, .writing-sparks-callout-inner {
  background: linear-gradient(115deg, #1a1937, #151226 74%, #2d1936);
}
.sparks-callout-icon { color: #f4b4dd; background: rgba(242, 161, 212, .12); }
.scroll-depth-layer { background: radial-gradient(ellipse at 80% var(--scroll-depth-light, 38%), rgba(242, 161, 212, .10), transparent 65%), radial-gradient(ellipse at 18% 75%, rgba(255, 208, 156, .06), transparent 65%); }
'''

SIGNAL_STYLES += r'''
/* Carry the warm palette through legacy chapter surfaces and decorative light. */
:root {
  --neon-gradient: linear-gradient(115deg, #c8a7ff, #f2a1d4, #ffd09c);
  --neon-glow: 0 0 20px rgba(242, 161, 212, .24);
  --neon-glow-strong: 0 0 32px rgba(242, 161, 212, .34), 0 0 64px rgba(255, 208, 156, .16);
}
.site-header { background: rgba(10, 9, 27, .96); }
.signal-menu, .signal-menu::backdrop { background: #0a091b; }
.signal-summary, .hero-footnote, .hero-baseline, .site-nav a, .signal-menu nav a { color: var(--muted); }
.site-nav .desktop-clineflow, .site-nav .desktop-clineflow:visited, .site-nav .desktop-clineflow:hover, .site-nav .desktop-clineflow:focus-visible { color: #00d4ff; }
.portrait-window { background: #1a1730; }
.plane-back { background: linear-gradient(150deg, rgba(200, 167, 255, .08), rgba(242, 161, 212, .16)); }
.plane-middle { background: linear-gradient(120deg, rgba(242, 161, 212, .14), transparent 60%); }
.plane-front { background: linear-gradient(145deg, rgba(255, 208, 156, .08), transparent 65%); }
.stage-index { color: #c5bbd9; }
.selected-work-link .sparks-icon { color: #c5b6dc; }
.selected-work-link--ai .sparks-icon, .selected-work-topic-group--ai .selected-work-topic-heading p, .selected-work-link--ai span { color: #edafd8; }
.selected-work-topic-group--ai { background: linear-gradient(115deg, rgba(132, 97, 200, .20), rgba(242, 161, 212, .08) 58%, transparent); }
.selected-work-link--ai { background: rgba(46, 30, 70, .76); box-shadow: inset 0 1px 0 rgba(242, 161, 212, .16); }
.selected-work-link--ai:hover, .selected-work-link--ai:focus-visible { background: rgba(69, 42, 93, .88); }
.project-card, .impact-card { background: #121126; }
.project-card-image-wrap, .video-frame { background: #0f0e20; }
.project-card-art {
  background: radial-gradient(circle at 70% 22%, rgba(242, 161, 212, .28), transparent 28%), linear-gradient(135deg, #1a1536, #111126 58%, #39213a);
  box-shadow: 0 20px 60px rgba(242, 161, 212, .14);
}
.project-card-art span { text-shadow: 0 0 34px rgba(242, 161, 212, .3); }
.paper-topics, .clineflow-installer-panel { background: linear-gradient(135deg, #1a1936, #121126); }
.paper-subtitle, .paper-topics li, .paper-perspective blockquote, .home-tooling-subtitle { color: #d5cee3; }
.home-tooling-showcase, .technical-writing { background: #0d0c1d; }
.home-tooling-visual { background: #15132b; box-shadow: 14px 20px 42px rgba(0, 0, 0, .36); }
.card-content .highlight { background: rgba(242, 161, 212, .12); color: #efb3db; }
.impact-coverage a { color: #d7c2ec; }
.book-card, .press-card, .citation-card, .citation-house-card, .interview-card { background: #15142a; }
.quote-section { background: #101022; }
.work-intro {
  background: radial-gradient(ellipse at 90% 60%, rgba(160, 95, 210, .30), transparent 60%), #0a091b;
}
.work-orbit span { background: linear-gradient(130deg, rgba(200, 167, 255, .08), rgba(242, 161, 212, .11)); box-shadow: 0 0 50px rgba(242, 161, 212, .10); }
.work-index a { color: #d2cde0; }
.signal-footer { background: #101022; }
.section-wayfinding .sparks-return { background: rgba(200, 167, 255, .08); color: #cec5dd; font-family: var(--font-sans); }
.section-wayfinding .sparks-return:hover { background: rgba(242, 161, 212, .14); color: #f2b3db; }
'''

SIGNAL_STYLES += r'''
/* Complete the variant in controls, selections, and the ClineFlow installer. */
::selection { background: rgba(242, 161, 212, .42); color: #fff9fd; }

.clineflow-callout.clineflow-installer { background: #0a091b; }
.clineflow-installer-panel {
  background: linear-gradient(135deg, #262047 0%, #18152f 70%, #321d3d 100%);
  box-shadow: 0 18px 50px rgba(0, 0, 0, .24);
}
.clineflow-installer-panel > p,
.clineflow-installer h3 span,
.copy-status { color: #eeb0d8; }
.clineflow-prompt-wrap {
  background: #111025;
  box-shadow: inset 0 1px 0 rgba(219, 190, 255, .08);
}
.clineflow-prompt-wrap code { color: #ebe5f4; }
.clineflow-copy-button {
  background: linear-gradient(110deg, #e7abd5, #ffc995);
  color: #2a1630;
  box-shadow: 0 10px 24px rgba(242, 161, 212, .15);
}
.clineflow-copy-button:hover,
.clineflow-copy-button:focus-visible {
  background: linear-gradient(110deg, #f5c0e4, #ffdbb2);
  outline-color: #f0acd6;
  box-shadow: 0 14px 30px rgba(255, 190, 144, .22);
}
.clineflow-masterclass-divider {
  background: linear-gradient(90deg, #f2a1d4 0%, rgba(255, 208, 156, .12) 100%);
}
.clineflow-masterclass-cta {
  color: #2a1630;
  background: linear-gradient(110deg, #e7abd5, #ffc995);
  box-shadow: 0 0 28px rgba(242, 161, 212, .20);
}
.clineflow-masterclass-cta:hover,
.clineflow-masterclass-cta:focus-visible {
  background: linear-gradient(110deg, #f5c0e4, #ffdbb2);
  box-shadow: 0 0 36px rgba(255, 190, 144, .28);
}
.clineflow-masterclass-cta {
  min-height: 48px;
  padding: .72rem 1rem;
  gap: .5rem;
  border-radius: 8px;
  font-family: var(--font-sans);
  font-size: .9rem;
  font-weight: 700;
  letter-spacing: -.01em;
}
.clineflow-masterclass-cta span {
  display: inline-block;
  font-size: 1.05em;
  transform: translateY(-.03em);
}
'''

SIGNAL_STYLES += r'''
/* Menu-aligned chapter introductions; product stories sit beneath each heading. */
.clineflow-callout.clineflow-installer { padding: 80px 48px; }
@media (max-width: 800px) {
  .clineflow-callout.clineflow-installer { padding: 56px 24px; }
}
.home-chapter-heading {
  display: grid;
  grid-template-columns: minmax(0, 1fr) auto;
  gap: 14px 32px;
  width: 100%;
  max-width: 1224px;
  margin: 0 auto clamp(36px, 5vw, 64px);
  text-align: left;
  position: relative;
  z-index: 1;
}
.home-chapter-title { display: flex; align-items: center; gap: 16px; min-width: 0; }
.home-chapter-heading .home-chapter-title h2 {
  margin: 0;
  color: var(--paper);
  font-size: clamp(2rem, 3.4vw, 3.25rem);
  font-weight: 500;
  line-height: 1.15;
  letter-spacing: -.04em;
  background: none;
  -webkit-text-fill-color: currentColor;
}
.home-chapter-icon { display: grid; place-items: center; flex: 0 0 48px; width: 48px; height: 48px; border-radius: 12px; color: var(--cyan); background: rgba(200,167,255,.09); }
.home-chapter-icon .sparks-icon { display: block; width: 27px; height: 27px; fill: currentColor; }
.home-chapter-heading > p { grid-column: 1; margin: 0; max-width: 58ch; font-family: var(--font-sans); font-size: clamp(.95rem, 1.3vw, 1.1rem); line-height: 1.65; color: var(--muted); }
.home-chapter-heading > .section-wayfinding { grid-column: 2; grid-row: 1 / 3; align-self: center; width: auto; margin: 0; }
.clineflow-installer-inner h3, .citations-intro h3, .meme-arcade-copy h3 { font-size: clamp(1.75rem, 2.8vw, 2.7rem); }
@media (max-width: 600px) {
  .home-chapter-heading { grid-template-columns: minmax(0,1fr); gap: 16px; }
  .home-chapter-heading > .section-wayfinding { grid-column: 1; grid-row: 3; align-self: start; }
  .home-chapter-heading .sparks-return { margin-left: 0; }
  .home-chapter-title { gap: 12px; }
  .home-chapter-icon { flex-basis: 40px; width: 40px; height: 40px; border-radius: 10px; }
  .home-chapter-icon .sparks-icon { width: 24px; height: 24px; }
}
'''

SIGNAL_STYLES += r'''
/* Balance the featured book's artwork and editorial hierarchy. */
#books .featured-book-section { padding: 24px 0 56px; margin-bottom: 32px; }
#books .featured-book-inner {
  max-width: 1120px;
  padding: 0;
  grid-template-columns: minmax(0, .88fr) minmax(0, 1.12fr);
  grid-template-areas: "cover heading" "cover details";
  gap: 20px clamp(32px, 5vw, 72px);
  align-items: start;
}
#books .featured-book-copy { display: contents; }
#books .featured-book-heading { grid-area: heading; align-self: end; }
#books .featured-book-details { grid-area: details; }
#books .featured-book-cover-link { grid-area: cover; align-self: center; width: 100%; max-width: 440px; margin: 0; }
#books .featured-book-cover { width: 100%; max-width: none; height: auto; box-shadow: 0 20px 48px #0004; }
#books .featured-book-copy h2 { font-size: clamp(1.8rem, 3vw, 2.65rem); font-weight: 500; line-height: 1.14; letter-spacing: -.035em; margin: 16px 0 0; text-wrap: balance; }
#books .featured-book-eyebrow { color: #c8a7ff; }
#books .featured-book-subtitle { font-size: clamp(1rem, 1.35vw, 1.15rem); line-height: 1.55; color: #e0d4f2; margin-bottom: 20px; }
#books .featured-book-description { font-size: 1rem; line-height: 1.7; margin: 0; max-width: 52ch; }
#books .featured-book-actions { margin-top: 28px; }
#books .featured-book-cta { min-height: 48px; align-items: center; font-size: .95rem; padding: 14px 24px; }
@media (max-width: 900px) {
  #books .featured-book-inner { grid-template-columns: minmax(0, 1fr); grid-template-areas: "heading" "cover" "details"; gap: 28px; max-width: 560px; }
  #books .featured-book-heading { text-align: center; }
  #books .featured-book-cover-link { max-width: 320px; }
  #books .featured-book-details { text-align: left; }
  #books .featured-book-actions { justify-content: flex-start; }
}
@media (max-width: 700px) {
  #books .featured-book-cover-link { max-width: none; }
  #books .featured-book-copy h2 { font-size: clamp(1.65rem, 6.5vw, 2rem); }
  #books .featured-book-cta { justify-content: center; width: 100%; }
  #books .featured-book-section { padding-bottom: 40px; }
}

/* Full-width editorial breaks with content aligned to the main page grid. */
.ai-sparks-callout, .ios-sparks-callout, .writing-sparks-callout { padding: 0 0 64px; }
.ai-sparks-callout-inner, .ios-sparks-callout-inner, .writing-sparks-callout-inner {
  position: relative;
  isolation: isolate;
  overflow: hidden;
  --bridge-gutter: max(48px, calc((100% - 1224px) / 2));
  max-width: none;
  width: 100%;
  border-radius: 0;
  padding: clamp(48px, 5vw, 80px) var(--bridge-gutter);
  padding-right: calc(var(--bridge-gutter) + 280px);
}
.ai-sparks-callout-inner, .ios-sparks-callout-inner, .writing-sparks-callout-inner { --bridge-accent: #d4f6ff; --bridge-light: #52d7f2; background: radial-gradient(ellipse at 94% 62%, rgba(137, 101, 238, .36), transparent 52%), linear-gradient(110deg, #0b6a88 0%, #275fa2 54%, #6a55c7 100%); }
.sparks-bridge-kicker { display: block; color: var(--bridge-accent); font: 600 .68rem/1.5 var(--font-sans); letter-spacing: .16em; text-transform: uppercase; margin-bottom: 24px; }
.ai-sparks-callout .sparks-callout-title, .ios-sparks-callout .sparks-callout-title, .writing-sparks-callout .sparks-callout-title { font-size: clamp(1.7rem, 2.8vw, 2.55rem); font-weight: 500; letter-spacing: -.035em; align-items: flex-start; }
.ai-sparks-callout p, .ios-sparks-callout p, .writing-sparks-callout p { color: #d1c8d8; max-width: 58ch; }
.ai-sparks-callout .sparks-callout-icon, .ios-sparks-callout .sparks-callout-icon, .writing-sparks-callout .sparks-callout-icon { background: transparent; color: var(--bridge-accent); }
.ai-sparks-callout .home-tooling-link, .ios-sparks-callout .home-tooling-link, .writing-sparks-callout .home-tooling-link { color: var(--bridge-accent); margin-top: 8px; gap: 20px; }
.sparks-bridge-art { position: absolute; right: var(--bridge-gutter); top: 50%; width: 210px; height: 220px; transform: translateY(-50%); pointer-events: none; z-index: -1; }
.sparks-bridge-art span { position: absolute; display: grid; place-items: center; inset: 28px; background: var(--bridge-light); border-radius: 24px; opacity: .12; box-shadow: 0 22px 40px #0002; }
.sparks-bridge-art span:last-child { opacity: 1; background: linear-gradient(140deg, #ffffff18, #ffffff04); color: var(--bridge-accent); }
.sparks-bridge-art .sparks-icon { width: 68px; height: 68px; fill: currentColor; opacity: .85; }
.sparks-bridge-art--ai span { border-radius: 50%; }
.sparks-bridge-art--ai span:first-child { transform: scale(1.4, .8) rotate(-35deg); }
.sparks-bridge-art--ai span:nth-child(2) { transform: scale(.8, 1.4) rotate(-35deg); }
.sparks-bridge-art--ai span:last-child { inset: 45px 40px; }
.sparks-bridge-art--ios span:first-child { transform: translate(-22px, 12px) rotate(-14deg); }
.sparks-bridge-art--ios span:nth-child(2) { transform: translate(18px, -14px) rotate(12deg); }
.sparks-bridge-art--ios span:last-child { inset: 20px 40px; border-radius: 30px; }
.sparks-bridge-art--writing span { border-radius: 4px 18px 4px 4px; }
.sparks-bridge-art--writing span:first-child { transform: translate(18px, -12px) rotate(12deg); }
.sparks-bridge-art--writing span:nth-child(2) { transform: translate(-16px, 10px) rotate(-12deg); }
.sparks-bridge-art--writing span:last-child { transform: rotate(-4deg); }
/* One native link covers the banner, including its decorative composition. */
[data-sparks-bridge] .home-tooling-link { position: static; }
[data-sparks-bridge] .home-tooling-link::after { content: ''; position: absolute; inset: 0; z-index: 3; }
[data-sparks-bridge]:focus-within { outline: 3px solid var(--bridge-accent); outline-offset: -6px; }
[data-sparks-bridge] .home-tooling-link:focus-visible { outline: none; }
[data-sparks-bridge] .home-tooling-link > span { transition: transform .2s ease; }
[data-sparks-bridge]:is(:hover, :focus-within) .home-tooling-link > span { transform: translateX(8px); }
[data-sparks-bridge] .sparks-bridge-art { perspective: 850px; }
@media (max-width: 700px) {
  .ai-sparks-callout, .ios-sparks-callout, .writing-sparks-callout { padding-bottom: 40px; }
  .ai-sparks-callout-inner, .ios-sparks-callout-inner, .writing-sparks-callout-inner { padding: 40px 24px; }
  .sparks-bridge-art { display: block; width: 112px; height: 112px; top: 20px; right: 24px; transform: none; }
  .sparks-bridge-art span { inset: 16px; border-radius: 16px; }
  .sparks-bridge-art--ai span:last-child { inset: 24px; }
  .sparks-bridge-art--ios span:last-child { inset: 12px 22px; border-radius: 18px; }
  .sparks-bridge-art .sparks-icon { width: 36px; height: 36px; }
  .sparks-bridge-kicker { margin-bottom: 20px; min-height: 72px; padding-right: 120px; font-size: .62rem; }
  .sparks-callout-title { gap: .4em; }
}
@media (prefers-reduced-motion: reduce) {
  [data-sparks-bridge] .home-tooling-link > span { transition: none; }
}
html[data-reduced-motion="true"] [data-sparks-bridge] .home-tooling-link > span { transition: none; }
'''

SIGNAL_STYLES += r'''
/* Shared topic-page system: content remains editorial while every page uses the
   same hierarchy, card language, and mobile rhythm. */
.topic-hero { display: grid; grid-template-columns: minmax(0, 1fr) minmax(200px, .5fr); gap: clamp(28px, 6vw, 96px); align-items: center; max-width: 1224px; margin: 0 auto; padding: clamp(112px, 15vw, 180px) 48px 72px; }
.topic-hero-copy h1 { font: 500 clamp(2.8rem, 7vw, 6.6rem)/.94 var(--font-sans); letter-spacing: -.065em; max-width: 10ch; margin: 20px 0; text-wrap: balance; }
.topic-hero--mobile .topic-hero-copy h1 { font-size: clamp(2.7rem, 5.6vw, 5.45rem); max-width: 11ch; }
.topic-hero.topic-hero--mobile { grid-template-columns: minmax(0, .9fr) minmax(0, 1.1fr); gap: clamp(32px, 4vw, 64px); }
.mobile-app-wall { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 28px 18px; min-width: 0; width: 100%; padding: 12px 0; }
.app-wall-item { display: flex; flex-direction: column; gap: 10px; min-width: 0; margin: 0; }
.app-wall-art { aspect-ratio: 1; width: 100%; overflow: hidden; border-radius: 23%; background: #151228; box-shadow: 0 10px 24px rgba(0,0,0,.24), 0 0 0 1px rgba(255,255,255,.1); }
.app-wall-art img { display: block; width: 100%; height: 100%; max-width: none; object-fit: cover; }
.app-wall-item figcaption { color: #ded9ed; font-size: .72rem; font-weight: 500; line-height: 1.4; text-align: center; overflow-wrap: normal; }
@media (max-width: 1000px) {
  .topic-hero.topic-hero--mobile { grid-template-columns: minmax(0, 1fr); gap: 36px; }
  .mobile-app-wall { max-width: 620px; gap: 26px 20px; }
}
@media (max-width: 480px) {
  .mobile-app-wall { grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 24px; }
  .app-wall-item figcaption { font-size: .8rem; }
}
.topic-hero-copy p, .catalog-section-header p { color: var(--muted); font-size: clamp(1rem, 1.6vw, 1.22rem); line-height: 1.7; max-width: 62ch; }
.topic-hero-actions { display: flex; margin-top: 28px; }
.topic-hero-action { display: inline-flex; align-items: center; gap: 10px; padding: 13px 19px; border-radius: 999px; background: linear-gradient(115deg, #16c8ed, #6f67ed); box-shadow: 0 10px 28px rgba(35, 126, 233, .25); color: #07101f; font-size: .9rem; font-weight: 800; text-decoration: none; transition: transform .2s ease, box-shadow .2s ease; }
.topic-hero-action:hover, .topic-hero-action:focus-visible { box-shadow: 0 14px 34px rgba(35, 126, 233, .42); transform: translateY(-2px); }
.topic-hero-art { min-height: 250px; display: grid; grid-template-columns: repeat(2, minmax(88px, 1fr)); align-content: center; justify-content: center; gap: 16px; padding: 30px; border-radius: 32px; background: radial-gradient(circle at 50% 40%, rgba(242, 175, 216, .26), transparent 60%), linear-gradient(135deg, rgba(123, 94, 196, .32), rgba(14, 12, 37, .7)); transform: rotate(2deg); }
.topic-hero-art > span { display: grid; place-items: center; min-height: 96px; border: 1px solid rgba(255,255,255,.12); border-radius: 24px; background: rgba(255,255,255,.06); color: #f0b5db; transform: rotate(-2deg); }
.topic-hero-art .sparks-icon { width: 48px; height: 48px; fill: currentColor; }
.topic-hero-art-tile img { width: 58px; height: 58px; object-fit: contain; border-radius: 15px; filter: drop-shadow(0 10px 18px rgba(0,0,0,.28)); }
.topic-hero-art--image { display: block; min-height: 0; padding: 0; overflow: hidden; background: #080a1b; transform: none; }
.topic-hero-art--image img { display: block; width: 100%; height: 100%; min-height: 340px; object-fit: cover; }
.topic-hero-art--square-image { aspect-ratio: 1 / 1; }
.topic-hero-art--square-image img { min-height: 0; aspect-ratio: 1 / 1; }
.topic-hero-art--press-loop { display: block; min-height: 0; padding: 0; overflow: visible; background: transparent; border-radius: 0; transform: none; }
.topic-hero.topic-hero--startups { grid-template-columns: minmax(0, 1.2fr) minmax(0, .8fr); gap: clamp(32px, 5vw, 72px); padding-top: clamp(110px, 10vw, 144px); padding-bottom: 48px; }
.topic-hero--startups .topic-hero-copy h1 { max-width: 13ch; font-size: clamp(2.8rem, 5.4vw, 4.8rem); line-height: 1.02; letter-spacing: -.055em; }
.topic-hero--startups .topic-hero-art--press-loop { width: 100%; max-width: 440px; justify-self: end; }
.press-hero-loop { position: relative; width: 100%; aspect-ratio: 400 / 268; overflow: hidden; border-radius: 16px; background: #0b0a12; box-shadow: 0 20px 60px rgba(0,0,0,.24); }
.press-hero-loop .press-display-image { position: absolute; inset: 0; display: block; width: 100%; height: 100%; object-fit: cover; opacity: 0; transform: scale(1.015); transition: opacity 180ms ease, transform 900ms ease-out; }
.press-hero-loop .press-display-image.is-active { opacity: 1; transform: scale(1); }
.press-display-caption { display: block; margin-top: 16px; text-align: center; color: var(--muted); font-size: .68rem; text-transform: uppercase; letter-spacing: .18em; }
html[data-reduced-motion="true"] .press-display-image { transition: none; }
@media (prefers-reduced-motion: reduce) { .press-display-image { transition: none !important; } }
@media (max-width: 850px) {
  .topic-hero.topic-hero--startups { grid-template-columns: minmax(0, 1fr); gap: 28px; padding-bottom: 32px; }
  .topic-hero--startups .topic-hero-copy h1 { max-width: 18ch; }
  .topic-hero--startups .topic-hero-art--press-loop { max-width: 440px; justify-self: center; }
}
.topic-hero-art--mobile-wall { grid-template-columns: repeat(4, minmax(0, 1fr)); grid-template-rows: repeat(2, minmax(0, 1fr)); grid-auto-flow: row; align-items: stretch; min-height: 0; gap: clamp(18px, 2.1vw, 32px); padding: clamp(22px, 2.7vw, 36px); transform: none; background: radial-gradient(circle at 24% 18%, rgba(27, 196, 248, .25), transparent 42%), radial-gradient(circle at 78% 80%, rgba(244, 178, 222, .24), transparent 50%), linear-gradient(145deg, rgba(72, 51, 134, .7), rgba(16, 15, 48, .9)); }
.topic-hero-art--mobile-wall .mobile-app-icon { position: relative; display: grid; grid-template-rows: 1fr auto; place-items: center; width: 100%; min-width: 0; min-height: 0; aspect-ratio: 1; padding: 0; overflow: hidden; border: 1px solid rgba(255,255,255,.14); border-radius: 18px; background: #0b0a17; box-shadow: 0 14px 24px rgba(3, 3, 18, .22); color: #f4c0e1; isolation: isolate; transform: none; }
.mobile-app-icon img { max-width: 80%; max-height: 54px; object-fit: contain; filter: drop-shadow(0 7px 10px rgba(0,0,0,.24)); }
.mobile-app-icon--wordmark img { width: 86%; max-height: 42px; filter: invert(1) drop-shadow(0 7px 10px rgba(0,0,0,.24)); }
.mobile-app-icon--app-icon { isolation: isolate; padding: 0; background: #0b0a17; }
.mobile-app-icon--app-icon img { position: absolute; inset: 0; z-index: -1; width: 100%; max-width: none; height: 100%; max-height: none; object-fit: cover; filter: none; }
.mobile-app-icon--app-icon::after { content: ""; position: absolute; inset: 45% 0 0; z-index: 0; background: linear-gradient(transparent, rgba(5, 4, 20, .78)); pointer-events: none; }
.mobile-app-icon--app-icon .mobile-app-icon-label { align-self: end; padding: 0 4px; text-shadow: 0 2px 8px rgba(0,0,0,.78); }
.mobile-app-icon--composed .sparks-icon { width: 42px; height: 42px; }
.mobile-app-icon-label { position: relative; z-index: 1; max-width: 100%; overflow: hidden; color: rgba(255,255,255,.92); font-size: .58rem; font-weight: 800; letter-spacing: .045em; line-height: 1.1; text-align: center; text-overflow: ellipsis; text-transform: uppercase; white-space: nowrap; }
.mobile-app-icon--meme-arcade { background: linear-gradient(145deg, #25104a, #7621b5); }
.mobile-app-icon--spreeai { background: linear-gradient(145deg, #22272c, #66524b); }
.mobile-app-icon--btwinfriends { background: linear-gradient(145deg, #5d1b72, #e363a7); }
.mobile-app-icon--twinchat { background: linear-gradient(145deg, #182b66, #5751be); }
.mobile-app-icon--community { background: linear-gradient(145deg, #211d4f, #a44e91); }
.mobile-app-icon--ultrakam { background: linear-gradient(145deg, #043f93, #1cb7e5); }
.mobile-app-icon--flyr { background: linear-gradient(145deg, #b32b55, #592450); }
.mobile-app-icon--viddy { background: linear-gradient(145deg, #e46e41, #8d2838); }
.topic-index { position: sticky; top: var(--header-clearance, 76px); z-index: 4; display: flex; gap: 8px; overflow-x: auto; max-width: 1224px; margin: 0 auto 12px; padding: 14px 48px; background: color-mix(in srgb, var(--ink) 90%, transparent); border-block: 1px solid rgba(255,255,255,.08); }
.topic-index a { flex: 0 0 auto; width: auto; white-space: nowrap; padding: 9px 13px; color: var(--muted); border-radius: 999px; font-size: .82rem; }
.topic-index a:hover, .topic-index a:focus-visible { color: var(--paper); background: rgba(255,255,255,.09); }
.catalog-section { max-width: 1224px; margin: 0 auto; padding: clamp(72px, 9vw, 128px) 48px; border-top: 1px solid rgba(255,255,255,.09); }
.catalog-section-header { display: grid; gap: 14px; max-width: 760px; margin-bottom: 36px; }
.catalog-section-header h2 { margin: 0; font: 500 clamp(2rem, 4vw, 3.8rem)/1 var(--font-sans); letter-spacing: -.055em; text-wrap: balance; }
.catalog-section-header p { margin: 0; }
.catalog-back, .catalog-section-header > a { color: #efb3d9; font-size: .9rem; font-weight: 700; width: fit-content; margin-top: 6px; }
.catalog-grid { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 14px; }
.catalog-card { min-height: 238px; display: flex; flex-direction: column; align-items: flex-start; padding: 26px; border: 1px solid rgba(255,255,255,.10); border-radius: 18px; background: linear-gradient(145deg, rgba(255,255,255,.08), rgba(255,255,255,.025)); }
.catalog-card--source { background: linear-gradient(145deg, rgba(103, 78, 171, .35), rgba(28, 19, 55, .72)); }
.catalog-card--article { background: linear-gradient(145deg, rgba(15, 100, 126, .34), rgba(27, 25, 65, .72)); }
.catalog-card--exit { background: linear-gradient(145deg, rgba(191, 104, 137, .32), rgba(40, 22, 58, .74)); }
.catalog-card-kind { min-height: 2.4em; color: #eeb2dc; font-size: .67rem; font-weight: 700; letter-spacing: .12em; line-height: 1.35; text-transform: uppercase; }
.catalog-card h3 { font-size: clamp(1.25rem, 2vw, 1.55rem); line-height: 1.1; letter-spacing: -.03em; margin: 18px 0 12px; }
.catalog-card p { color: var(--muted); line-height: 1.6; margin: 0 0 20px; }
.catalog-card-meta { margin: -6px 0 20px; color: var(--muted); font-size: .74rem; }
.catalog-card a { margin-top: auto; color: #f2b3dc; font-size: .9rem; font-weight: 700; }
.repository-list, .release-list { list-style: none; padding: 0; margin: 0; display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 10px; }
.repository-list a { display: flex; justify-content: space-between; gap: 10px; padding: 17px; border-radius: 10px; color: var(--paper); background: rgba(255,255,255,.055); }
.repository-list a:hover, .repository-list a:focus-visible { background: rgba(235, 174, 216, .18); }
.startup-metrics { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); max-width: 1128px; margin: 0 auto; padding: 0 48px 34px; gap: 12px; }
.startup-metrics > div { padding: 22px; background: rgba(255,255,255,.055); border-radius: 14px; }
.startup-metrics strong { display: block; font-size: 2rem; letter-spacing: -.05em; color: #f2b3dc; }
.startup-metrics span { color: var(--muted); font-size: .8rem; }
.release-list { grid-template-columns: 1fr; }
.release-list li { display: grid; grid-template-columns: 110px minmax(0, 1fr) 150px; gap: 18px; padding: 18px 0; border-bottom: 1px solid rgba(255,255,255,.1); }
.release-list span, .release-list small { color: var(--muted); }
.release-list a { color: var(--paper); }
.compatibility-page { max-width: 800px; margin: 0 auto; padding: 160px 48px 96px; }
.compatibility-page h1 { font-size: clamp(2.6rem, 6vw, 5rem); letter-spacing: -.06em; margin: 18px 0; }
.selected-work-intro { max-width: 56ch; color: var(--muted); }
.selected-work-grid--directory { grid-template-columns: repeat(2, minmax(0, 1fr)); }
.selected-work-link { grid-template-columns: 26px minmax(0, 1fr) 18px; }
.selected-work-description { grid-column: 2; color: var(--muted); font-size: .78rem; line-height: 1.4; }
.selected-work-link .sparks-arrow { grid-column: 3; grid-row: 1 / span 2; align-self: center; }
.resume-appendix { padding-bottom: 80px; }
@media (max-width: 900px) { .catalog-grid { grid-template-columns: repeat(2, minmax(0, 1fr)); } .repository-list { grid-template-columns: repeat(2, minmax(0, 1fr)); } .topic-hero { grid-template-columns: 1fr; } .topic-hero-art { max-width: 460px; } .topic-hero-art--image { max-width: 420px; } }
@media (max-width: 700px) { .topic-hero, .catalog-section, .compatibility-page { padding-left: 24px; padding-right: 24px; } .topic-hero { padding-top: 118px; padding-bottom: 48px; } .topic-hero-copy h1 { font-size: clamp(2.5rem, 13vw, 4.4rem); } .topic-hero--mobile .topic-hero-copy h1 { font-size: clamp(2.4rem, 12vw, 3.75rem); } .topic-index { top: var(--header-clearance, 64px); padding: 12px 24px; } .catalog-section { padding-top: 64px; padding-bottom: 72px; } .catalog-grid, .repository-list { grid-template-columns: 1fr; } .catalog-card { min-height: 0; padding: 22px; } .startup-metrics { grid-template-columns: repeat(2, 1fr); padding: 0 24px 18px; } .release-list li { grid-template-columns: 1fr; gap: 5px; } .topic-hero-art { min-height: 170px; grid-template-columns: repeat(4, 1fr); padding: 16px; } .topic-hero-art > span { min-height: 72px; border-radius: 16px; } .topic-hero-art .sparks-icon { width: 34px; height: 34px; } .topic-hero-art-tile img { width: 42px; height: 42px; border-radius: 11px; } .topic-hero-art--image { min-height: 0; padding: 0; } .topic-hero-art--image img { min-height: 0; aspect-ratio: 1 / 1.15; } .topic-hero-art--square-image img { aspect-ratio: 1 / 1; } .topic-hero-art--press-loop { min-height: 0; padding: 0; } .press-hero-loop { width: 100%; gap: 16px 24px; } .press-hero-loop img { height: 72px; } .topic-hero-art--mobile-wall { grid-template-columns: repeat(2, minmax(0, 1fr)); grid-template-rows: repeat(4, minmax(0, 1fr)); min-height: 0; gap: 16px; padding: 18px; } .topic-hero-art--mobile-wall .mobile-app-icon { min-height: 0; border-radius: 16px; } .mobile-app-icon img { max-height: 39px; } .mobile-app-icon--wordmark img { max-height: 30px; } .mobile-app-icon--app-icon img { max-height: none; } .mobile-app-icon--composed .sparks-icon { width: 34px; height: 34px; } .mobile-app-icon-label { font-size: .56rem; } .selected-work-grid--directory { grid-template-columns: 1fr; } }
'''

SIGNAL_STYLES += r'''
.home-research-row { max-width: 1224px; margin: 0 auto; padding: 24px 48px 80px; }
.home-research-copy { padding: clamp(32px, 5vw, 60px); border-radius: 24px; background: linear-gradient(125deg, rgba(70, 42, 109, .7), rgba(31, 21, 52, .88)); border: 1px solid rgba(242, 175, 216, .16); }
.home-research-copy h2 { max-width: 18ch; margin: 14px 0; font: 500 clamp(1.9rem, 4vw, 3.3rem)/1.03 var(--font-sans); letter-spacing: -.05em; }
.home-research-copy p { max-width: 62ch; color: var(--muted); line-height: 1.7; }
.home-research-actions { display: flex; flex-wrap: wrap; gap: 20px; margin-top: 28px; }
.home-research-actions a { color: #f1b4dc; font-size: .92rem; font-weight: 700; }
@media (max-width: 700px) { .home-research-row { padding: 16px 24px 48px; } .home-research-copy { padding: 28px 24px; } }
'''

SIGNAL_STYLES += r'''
/* Reuse the deployed alternating rows. Each child is a complete row, and
   the legacy media-first mobile breakpoint remains in control. */
.portfolio-rows { display: block; }
.portfolio-row { width: 100%; }
.portfolio-row + .portfolio-row { border-top: 1px solid rgba(255,255,255,.08); }
.portfolio-row .home-tooling-visual { min-width: 0; width: 100%; }
.portfolio-row .home-tooling-visual img { aspect-ratio: auto; height: auto; }
.portfolio-row .home-tooling-visual .video-frame { border-radius: 4px; }
.portfolio-row .home-tooling-visual .showcase-media { position: relative; display: block; margin: 0; }
.portfolio-row .home-tooling-visual .showcase-media figcaption,
.portfolio-row .home-tooling-visual .showcase-media > span { position: absolute; left: 18px; bottom: 18px; max-width: calc(100% - 36px); padding: 7px 10px; border: 1px solid rgba(255,255,255,.16); border-radius: 3px; background: rgba(9,8,23,.82); color: #fff; font: 700 .68rem/1.25 var(--font-sans); letter-spacing: .08em; text-transform: uppercase; box-shadow: 0 8px 24px rgba(0,0,0,.25); }
.portfolio-row .home-tooling-visual .showcase-media:hover figcaption,
.portfolio-row .home-tooling-visual .showcase-media:hover > span { background: rgba(32,24,68,.9); }
.portfolio-row-actions { display: flex; flex-wrap: wrap; gap: 12px 24px; margin-top: 24px; }
.portfolio-row--book .home-tooling-visual { max-width: 440px; justify-self: center; }
.portfolio-row--book .home-tooling-visual img { object-fit: contain; }
.repository-deck { display: block; }
.repository-card { display: grid; grid-template-columns: minmax(0, .75fr) minmax(0, 1.25fr); gap: 32px; padding: 32px 0; border-top: 1px solid rgba(255,255,255,.1); align-items: center; }
.repository-visual { display: flex; align-items: center; gap: 18px; min-width: 0; padding: 24px; border-radius: 4px; background: #15132b; }
.repository-visual img { width: 52px; height: 52px; border-radius: 50%; object-fit: contain; }
.repository-visual code { overflow-wrap: anywhere; color: #d7d1eb; font: .8rem/1.6 ui-monospace, SFMono-Regular, Menlo, monospace; }
.repository-visual code span { color: #f0afd9; }
.repository-kicker { color: #cdbdf9; font-size: .65rem; letter-spacing: .15em; text-transform: uppercase; }
.repository-copy { min-width: 0; }
.repository-copy h3 { font-size: 1.5rem; margin: 12px 0; overflow-wrap: anywhere; }
.repository-copy p { color: var(--muted); line-height: 1.65; margin-bottom: 16px; }
.repository-copy small { display: block; color: var(--muted); margin-bottom: 18px; }
.repository-copy a { color: #f1b1d9; font-weight: 600; }
.catalog-feature > .clineflow-callout.clineflow-installer,
.catalog-feature > .meme-arcade-callout { padding: 40px 0; background: transparent; }
.catalog-feature + .portfolio-row { border-top: 1px solid rgba(255,255,255,.08); }
/* Startup case studies: contribution narrative, product media, sourced evidence. */
.startup-cases { display: grid; gap: 64px; }
main .startup-case[id] { scroll-margin-top: 72px; }
.startup-case { --case-accent: #c8a7ff; --case-glow: 154,112,235; padding: clamp(24px,3.2vw,44px); border: 1px solid rgba(var(--case-glow),.2); border-radius: 18px; background: radial-gradient(ellipse at 100% 0,rgba(var(--case-glow),.11),transparent 55%),#100e21; min-width: 0; }
.startup-case--cyan { --case-accent: #92dbea; --case-glow: 80,182,211; }
.startup-case--pink { --case-accent: #efb3d9; --case-glow: 212,123,178; }
.startup-case-header { display: flex; align-items: center; justify-content: space-between; gap: 24px; padding-bottom: 30px; border-bottom: 1px solid rgba(255,255,255,.1); }
.startup-case-identity { display: flex; align-items: center; gap: 18px; min-width: 0; }
.startup-case-icon { display: grid; place-items: center; flex: 0 0 52px; width: 52px; height: 52px; border-radius: 14px; color: var(--case-accent); background: rgba(var(--case-glow),.14); }
.startup-case-icon svg { width: 28px; height: 28px; fill: currentColor; }
.startup-case-icon--app { overflow: hidden; padding: 0; background: #0b0a17; box-shadow: 0 7px 18px rgba(0,0,0,.24); }
.startup-case-icon--app img { display: block; width: 100%; height: 100%; object-fit: cover; }
.startup-case .eyebrow { color: var(--case-accent); font-size: .68rem; letter-spacing: .14em; }
.startup-case-header h3 { margin: 8px 0 0; font: 500 clamp(1.9rem,3vw,3rem)/1.08 var(--font-sans); letter-spacing: -.04em; }
.startup-case-role { margin: 0; max-width: 29ch; color: #ece5f6; font-size: .86rem; line-height: 1.6; text-align: right; }
.startup-case-role span { display: block; color: var(--muted); font-size: .8rem; margin-top: 5px; }
.startup-case-body { display: grid; grid-template-columns: minmax(0,1.05fr) minmax(0,1fr); gap: clamp(28px,4vw,52px); align-items: center; padding: 36px 0; }
.startup-case--reverse .startup-case-media { order: 2; }
.startup-case-media { min-width: 0; overflow: hidden; border-radius: 8px; }
.startup-case-media img { display: block; width: 100%; height: auto; }
.startup-case-media .showcase-media { position: relative; display: block; margin: 0; }
.startup-case-media .showcase-media figcaption { position: absolute; left: 18px; bottom: 18px; max-width: calc(100% - 36px); padding: 7px 10px; border: 1px solid rgba(255,255,255,.16); border-radius: 3px; background: rgba(9,8,23,.82); color: #fff; font: 700 .68rem/1.25 var(--font-sans); letter-spacing: .08em; text-transform: uppercase; box-shadow: 0 8px 24px rgba(0,0,0,.25); }
.startup-case-media .video-frame { margin: 0; }
.startup-case-contribution { min-width: 0; }
.startup-case-contribution h4 { margin: 14px 0 18px; font: 500 clamp(1.5rem,2.2vw,2rem)/1.2 var(--font-sans); letter-spacing: -.025em; text-wrap: balance; }
.startup-case-contribution > p { color: var(--muted); font-size: .96rem; line-height: 1.75; margin: 0 0 22px; }
.startup-contribution-sources { display: flex; flex-wrap: wrap; gap: 16px; }
.startup-source { display: block; width: fit-content; font-size: .72rem; line-height: 1.5; font-weight: 600; color: var(--case-accent); text-decoration: underline; text-underline-offset: 4px; }
.startup-source:hover { color: #fff; }
.startup-source-kind { display: block; color: var(--muted); font-size: .65rem; font-weight: 400; margin-top: 5px; }
.startup-case-action { display: inline-flex; align-items: center; min-height: 38px; padding: 0 14px; border: 1px solid rgba(var(--case-glow),.5); border-radius: 999px; color: #fff; font-size: .76rem; font-weight: 700; text-decoration: none; transition: background-color .2s ease, border-color .2s ease; }
.startup-case-action:hover { border-color: var(--case-accent); background: rgba(var(--case-glow),.16); color: #fff; }
.project-cases .startup-case { background: radial-gradient(ellipse at 100% 0,rgba(var(--case-glow),.14),transparent 56%),linear-gradient(145deg,rgba(255,255,255,.02),transparent 45%),#100e21; }
.startup-highlights { display: grid; grid-template-columns: repeat(4,minmax(0,1fr)); list-style: none; margin: 0; padding: 0; border-top: 1px solid rgba(255,255,255,.12); }
.startup-highlight { display: flex; flex-direction: column; min-width: 0; padding: 26px 18px 0; border-left: 1px solid rgba(255,255,255,.09); }
.startup-highlight:first-child { border-left: 0; padding-left: 0; }
.startup-highlight:last-child { padding-right: 0; }
.startup-highlight-scope { display: block; font-size: .62rem; line-height: 1.6; letter-spacing: .06em; text-transform: uppercase; color: var(--muted); min-height: 2.6em; }
.startup-highlight-value { display: flex; align-items: center; min-height: 2.5em; color: var(--case-accent); font: 500 clamp(1.75rem,2.6vw,2.5rem)/1.15 var(--font-sans); letter-spacing: -.045em; overflow-wrap: anywhere; }
.startup-highlight-value--words { font-size: clamp(1.4rem,2vw,1.85rem); min-height: 3.35em; }
.startup-highlight h4 { margin: 0 0 12px; font: 600 .86rem/1.45 var(--font-sans); }
.startup-highlight > p { color: var(--muted); font-size: .8rem; line-height: 1.65; margin: 0 0 20px; }
.startup-highlight .startup-source { margin-top: auto; }
.startup-metrics > a { display: flex; flex-direction: column; align-items: flex-start; padding: 24px; border-top: 1px solid rgba(200,167,255,.25); background: linear-gradient(145deg,rgba(200,167,255,.07),transparent); border-radius: 10px; min-width: 0; }
.startup-metrics .startup-metric-company { color: #f4ecff; font-weight: 600; font-size: .85rem; margin-bottom: 12px; }
.startup-metrics > a strong { margin-bottom: 8px; }
.startup-metrics > a small { color: var(--muted); font-size: .65rem; margin-top: 16px; }
.startup-metrics > a:hover { background-color: rgba(200,167,255,.06); }
.startup-case a:focus-visible, .startup-metrics a:focus-visible { outline: 2px solid #efb3d9; outline-offset: 5px; border-radius: 3px; }
.startup-hero-stats { max-width: 1224px; margin: 0 auto; padding: 0 48px 38px; }
.startup-hero-stats .stats-row { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 0; margin: 0; padding: 0; }
.startup-hero-stats .stat-item { padding: 4px 32px; text-align: left; border-right: 1px solid var(--line); }
.startup-hero-stats .stat-item:first-child { padding-left: 0; }
.startup-hero-stats .stat-item:last-child { padding-right: 0; border-right: 0; }
.startup-hero-stats .stat-item .value { font-size: clamp(2rem, 4vw, 3.5rem); color: var(--paper); font-weight: 400; letter-spacing: -.04em; line-height: 1.15; }
.startup-hero-stats .stat-item .label { color: var(--muted); font-size: .75rem; letter-spacing: .13em; margin-top: 10px; }
.startup-counter-company { margin-bottom: 12px; color: var(--paper); font-size: .85rem; font-weight: 600; }
.startup-counter-source { display: block; width: fit-content; margin-top: 16px; color: var(--muted); font-size: .64rem; line-height: 1.5; }
.startup-counter-source:hover { color: var(--cyan); }
@media (max-width: 800px) {
  .startup-hero-stats { padding: 0 24px 32px; }
  .startup-hero-stats .stats-row { grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 24px 0; }
  .startup-hero-stats .stat-item { padding: 4px 20px; }
  .startup-hero-stats .stat-item:nth-child(odd) { padding-left: 0; }
  .startup-hero-stats .stat-item:nth-child(even) { border-right: 0; }
}
@media (max-width: 1000px) {
  .startup-highlights { grid-template-columns: repeat(2,minmax(0,1fr)); }
  .startup-highlight { padding: 24px; }
  .startup-highlight:nth-child(odd) { border-left: 0; padding-left: 0; }
  .startup-highlight:nth-child(even) { padding-right: 0; }
  .startup-highlight:nth-child(n+3) { border-top: 1px solid rgba(255,255,255,.09); }
  .startup-case-body { grid-template-columns: minmax(0,1fr); }
  .startup-case--reverse .startup-case-media { order: 0; }
}
@media (max-width: 600px) {
  .startup-cases { gap: 32px; }
  .startup-case { padding: 22px; border-radius: 12px; }
  .startup-case-header { align-items: flex-start; flex-direction: column; gap: 16px; padding-bottom: 22px; }
  .startup-case-role { text-align: left; max-width: none; }
  .startup-case-body { padding: 24px 0; }
  .startup-highlights { grid-template-columns: minmax(0,1fr); }
  .startup-highlight, .startup-highlight:first-child, .startup-highlight:nth-child(even) { padding: 24px 0; border-left: 0; border-top: 1px solid rgba(255,255,255,.09); }
  .startup-highlight:first-child { border-top: 0; }
  .startup-highlight:last-child { padding-bottom: 0; }
  .startup-highlight-scope { min-height: 0; }
  .startup-highlight-value, .startup-highlight-value--words { min-height: 0; font-size: 2.25rem; margin: 14px 0 10px; }
  .startup-metrics > a { padding: 18px; }
  .startup-hero-stats .stats-row { grid-template-columns: repeat(2, minmax(0, 1fr)); row-gap: 24px; }
  .startup-hero-stats .stat-item, .startup-hero-stats .stat-item:first-child { padding: 4px 16px; }
  .startup-hero-stats .stat-item:nth-child(odd) { padding-left: 0; }
  .startup-hero-stats .stat-item:nth-child(even) { border-right: 0; }
}
@media (max-width: 700px) {
  .portfolio-row--book .home-tooling-visual { max-width: 100%; }
  .repository-card { grid-template-columns: minmax(0, 1fr); gap: 24px; }
}
.wwdc14-feature.wwdc14-apps-showcase { display: flex; align-items: center; min-height: 900px; padding: clamp(100px, 10vw, 160px) 48px; background: radial-gradient(ellipse at 65% 45%, rgba(200, 167, 255, .10), transparent 62%), var(--ink); }
.wwdc14-apps-showcase .wwdc14-inner { width: 100%; max-width: 1320px; gap: clamp(40px, 6vw, 96px); grid-template-columns: minmax(0, 1fr) minmax(0, 1.1fr); }
.wwdc14-apps-showcase .wwdc14-copy h2 { margin: 28px 0; font-size: clamp(2.75rem, 5vw, 4.8rem); line-height: 1.08; letter-spacing: -.045em; }
.wwdc14-apps-showcase .wwdc14-description { margin-top: 28px; font-size: 1.125rem; line-height: 1.8; }
.wwdc14-apps-showcase .wwdc14-actions { margin-top: 36px; gap: 20px 28px; }
@media (max-width: 800px) {
  .wwdc14-feature.wwdc14-apps-showcase { min-height: 0; padding: 88px 24px 104px; }
  .wwdc14-apps-showcase .wwdc14-inner { grid-template-columns: minmax(0, 1fr); gap: 56px; }
  .wwdc14-apps-showcase .wwdc14-copy h2 { font-size: clamp(2.5rem, 9vw, 4rem); }
}
'''
