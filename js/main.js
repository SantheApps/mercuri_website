// Load components when DOM is ready
document.addEventListener('DOMContentLoaded', function() {
    const initMetaPixel = () => {
        // Production only. Meta's Conversions API Gateway forwards these browser events to Meta as server
        // events, so a pixel running on localhost, 127.0.0.1 or a preview copy logs real Leads (19 Nov).
        if (window.fbq || !['mercuri.cx', 'www.mercuri.cx'].includes(location.hostname)) return;

        !function(f,b,e,v,n,t,s)
        {if(f.fbq)return;n=f.fbq=function(){n.callMethod?
        n.callMethod.apply(n,arguments):n.queue.push(arguments)};
        if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version='2.0';
        n.queue=[];t=b.createElement(e);t.async=!0;
        t.src=v;s=b.getElementsByTagName(e)[0];
        s.parentNode.insertBefore(t,s)}(window, document,'script',
        'https://connect.facebook.net/en_US/fbevents.js');
        fbq('init', '1625917745253902');
        fbq('track', 'PageView');
        fbq('track', 'ViewContent');

        const metaParams = new URLSearchParams(window.location.search);
        if (metaParams.get('fb_test') === '1') {
            const testEventCode = metaParams.get('fb_test_code');
            const testOptions = testEventCode ? { test_event_code: testEventCode } : undefined;
            fbq('trackCustom', 'MercuriTestEvent', { source: 'fb_test' }, testOptions);
        }
    };

    const initTikTokPixel = () => {
        if (window.ttq) return;

        !function (w, d, t) {
            w.TiktokAnalyticsObject = t;
            var ttq = w[t] = w[t] || [];
            ttq.methods = ["page", "track", "identify", "instances", "debug", "on", "off", "once", "ready", "alias", "group", "enableCookie", "disableCookie", "holdConsent", "revokeConsent", "grantConsent"];
            ttq.setAndDefer = function (obj, method) {
                obj[method] = function () {
                    obj.push([method].concat(Array.prototype.slice.call(arguments, 0)));
                };
            };
            for (var i = 0; i < ttq.methods.length; i++) {
                ttq.setAndDefer(ttq, ttq.methods[i]);
            }
            ttq.instance = function (id) {
                var instance = ttq._i[id] || [];
                for (var i = 0; i < ttq.methods.length; i++) {
                    ttq.setAndDefer(instance, ttq.methods[i]);
                }
                return instance;
            };
            ttq.load = function (id, config) {
                var src = "https://analytics.tiktok.com/i18n/pixel/events.js";
                var partner = config && config.partner;
                ttq._i = ttq._i || {};
                ttq._i[id] = [];
                ttq._i[id]._u = src;
                ttq._t = ttq._t || {};
                ttq._t[id] = +new Date();
                ttq._o = ttq._o || {};
                ttq._o[id] = config || {};
                var script = document.createElement("script");
                script.type = "text/javascript";
                script.async = true;
                script.src = src + "?sdkid=" + id + "&lib=" + t;
                var firstScript = document.getElementsByTagName("script")[0];
                firstScript.parentNode.insertBefore(script, firstScript);
            };

            ttq.load('D6JD1URC77U61H03N0BG');
            ttq.page();
        }(window, document, 'ttq');
    };


    const ensureFavicon = () => {
        const iconHref = 'assets/images/mercuri-logo-32px.png';
        const appleHref = 'assets/images/mercuri-logo-192px.png';

        if (!document.querySelector('link[rel="icon"], link[rel="shortcut icon"]')) {
            const iconLink = document.createElement('link');
            iconLink.rel = 'icon';
            iconLink.type = 'image/png';
            iconLink.href = iconHref;
            document.head.appendChild(iconLink);
        }

        if (!document.querySelector('link[rel="apple-touch-icon"]')) {
            const appleLink = document.createElement('link');
            appleLink.rel = 'apple-touch-icon';
            appleLink.href = appleHref;
            document.head.appendChild(appleLink);
        }
    };

    const initWhatsAppWidget = () => {
        if (document.getElementById('whatsapp-widget')) return;

        const phoneRaw = '+91 89714 76855';
        const message = 'I have a question about Mercuri';
        const phone = phoneRaw.replace(/[^\d]/g, '');
        if (!phone) return;

        const styleId = 'whatsapp-widget-styles';
        if (!document.getElementById(styleId)) {
            const style = document.createElement('style');
            style.id = styleId;
            style.textContent = `
                .whatsapp-widget {
                    position: fixed;
                    right: 20px;
                    bottom: 20px;
                    z-index: 9999;
                    display: inline-flex;
                    align-items: center;
                    justify-content: center;
                    background: #25D366;
                    color: #fff;
                    border-radius: 999px;
                    width: 52px;
                    height: 52px;
                    padding: 0;
                    box-shadow: 0 10px 20px rgba(37, 211, 102, 0.28);
                    font-weight: 700;
                    font-size: 12px;
                    text-decoration: none;
                    transition: transform 180ms ease, box-shadow 180ms ease, opacity 180ms ease;
                }
                .whatsapp-widget:hover {
                    transform: translateY(-2px) scale(1.02);
                    box-shadow: 0 14px 26px rgba(37, 211, 102, 0.38);
                }
                .whatsapp-widget:focus-visible {
                    outline: 2px solid #9B5E1C;
                    outline-offset: 3px;
                }
                .whatsapp-widget__icon {
                    width: 24px;
                    height: 24px;
                    display: inline-flex;
                    align-items: center;
                    justify-content: center;
                    line-height: 1;
                }
                .whatsapp-widget__icon svg {
                    width: 22px;
                    height: 22px;
                    display: block;
                    fill: #fff;
                }
                .whatsapp-widget__icon img {
                    width: 24px;
                    height: 24px;
                    display: block;
                }
                .whatsapp-widget__label {
                    position: absolute;
                    width: 1px;
                    height: 1px;
                    padding: 0;
                    margin: -1px;
                    overflow: hidden;
                    clip: rect(0, 0, 0, 0);
                    white-space: nowrap;
                    border: 0;
                }
                @media (max-width: 640px) {
                    .whatsapp-widget {
                        right: 16px;
                        bottom: 16px;
                        width: 48px;
                        height: 48px;
                    }
                }
            `;
            document.head.appendChild(style);
        }

        const link = document.createElement('a');
        link.id = 'whatsapp-widget';
        link.className = 'whatsapp-widget';
        link.href = `https://wa.me/${phone}?text=${encodeURIComponent(message)}`;
        link.target = '_blank';
        link.rel = 'noopener';
        link.setAttribute('aria-label', 'Chat with Mercuri on WhatsApp');
        link.innerHTML = `
            <span class="whatsapp-widget__icon" aria-hidden="true">
                <img alt="" src="assets/images/whatsapp-48.webp" width="24" height="24"/>
            </span>
            <span class="whatsapp-widget__label">Chat on WhatsApp</span>
        `;

        document.body.appendChild(link);
    };

    ensureFavicon();
    initMetaPixel();
    initTikTokPixel();
    initWhatsAppWidget();

    const applyMobileFullWidthButtons = (root = document) => {
        const candidates = root.querySelectorAll('a, button');
        candidates.forEach((el) => {
            const cls = typeof el.className === 'string' ? el.className : '';
            if (!/\bpx-(4|5|6|8|10|12)\b/.test(cls)) return;
            if (!/\bpy-\d/.test(cls)) return;
            if (/\brounded-full\b/.test(cls)) return;

            el.classList.add('w-full', 'sm:w-auto');
        });
    };

    const loadComponent = (elementId, path, onLoad) => {
        const element = document.getElementById(elementId);
        if (!element) return;
        // Already inlined by scripts/inline_components.py: just run the init.
        if (element.children.length) {
            if (typeof onLoad === 'function') onLoad();
            return;
        }

        fetch(path, { cache: 'no-store' })
            .then((response) => {
                if (!response.ok) {
                    throw new Error(`Failed to load ${path}`);
                }
                return response.text();
            })
            .then((html) => {
                element.innerHTML = html;
                if (typeof onLoad === 'function') {
                    onLoad();
                }
            })
            .catch((error) => {
                console.error(error);
            });
    };

    const setupGlobalMobileDrawer = () => {
        const toggleDrawer = (open) => {
            const drawer = document.getElementById('mobile-drawer');
            const toggle = document.getElementById('mobile-menu-toggle');
            const icon = document.getElementById('mobile-menu-icon');
            if (!drawer || !toggle) return;

            if (open) {
                drawer.classList.remove('hidden');
                drawer.setAttribute('aria-hidden', 'false');
                toggle.setAttribute('aria-expanded', 'true');
                if (icon) icon.textContent = 'close';
            } else {
                drawer.classList.add('hidden');
                drawer.setAttribute('aria-hidden', 'true');
                toggle.setAttribute('aria-expanded', 'false');
                if (icon) icon.textContent = 'menu';
            }
        };

        document.addEventListener('click', (event) => {
            const target = event.target;
            const toggle = target.closest && target.closest('#mobile-menu-toggle');
            const overlay = target.closest && target.closest('#mobile-drawer-overlay');
            const closeBtn = target.closest && target.closest('#mobile-drawer-close');
            const drawerLink = target.closest && target.closest('#mobile-drawer a');

            if (toggle) {
                const drawer = document.getElementById('mobile-drawer');
                if (!drawer) return;
                const isHidden = drawer.classList.contains('hidden');
                toggleDrawer(isHidden);
                return;
            }

            if (overlay || closeBtn || drawerLink) {
                toggleDrawer(false);
            }
        });

        document.addEventListener('keydown', (event) => {
            const drawer = document.getElementById('mobile-drawer');
            if (event.key !== 'Escape' || !drawer || drawer.classList.contains('hidden')) return;
            toggleDrawer(false);
            document.getElementById('mobile-menu-toggle')?.focus();
        });

        window.addEventListener('resize', () => {
            if (window.innerWidth >= 768) {
                toggleDrawer(false);
            }
        });
    };

    setupGlobalMobileDrawer();
    document.getElementById('theme-toggle')?.setAttribute('aria-pressed', document.documentElement.classList.contains('dark'));
    applyMobileFullWidthButtons();
    // The drawer is driven by setupGlobalMobileDrawer's document listener; a second listener on the toggle cancels it out.
    loadComponent('header-placeholder', 'components/header.html', () => {
        applyMobileFullWidthButtons(document.getElementById('header-placeholder'));
    });
    loadComponent('footer-placeholder', 'components/footer.html', () => {
        applyMobileFullWidthButtons(document.getElementById('footer-placeholder'));
    });
});

// "Invite a friend" opens as a pop-up (js/invite.js, loaded on first use). The link still works as a plain page
// without JS, with modifier keys, and on the invite page itself.
const onInvitePage = /invite-a-friend\.html$/.test(location.pathname);
function openInvite(kind) {
    if (window.MercuriInvite) return window.MercuriInvite.open(kind);
    const s = document.createElement('script');
    s.src = 'js/invite.js';
    s.onload = function () { window.MercuriInvite.open(kind); };
    document.head.appendChild(s);
}
document.addEventListener('click', function (e) {
    const a = e.target.closest && e.target.closest('a[href*="invite-a-friend.html"]');
    if (!a || e.defaultPrevented || e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
    if (onInvitePage) return;
    e.preventDefault();
    openInvite('friend');
});

// "Get started" links go to the app's sign-up. A click is the Lead (Meta) and generate_lead (GA4), with the
// first-touch attribution below. ponytail: counts clicks, not finished sign-ups; track sign-ups in the app if
// that gap matters. The browser Lead only: the server-side Lead came from the invite form's Apps Script.
document.addEventListener('click', function (e) {
    const a = e.target.closest && e.target.closest('a[href^="https://client.mercuri.cx/auth/signup"]');
    if (!a || e.defaultPrevented) return;
    let touch = {};
    try { touch = JSON.parse(sessionStorage.getItem('mercuri_first_touch')) || {}; } catch (err) {}
    if (window.gtag) gtag('event', 'generate_lead', { method: 'signup_click', ...touch });
    if (!window.fbq) return;
    fbq('track', 'Lead', { content_name: 'Get started' });
    // Same-tab clicks wait a moment so the pixel's request isn't cancelled by the page leaving.
    if (e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey || a.target === '_blank') return;
    e.preventDefault();
    setTimeout(function () { location.href = a.href; }, 300);
});

// First-touch attribution, sent with the Get started Lead above. Stored once per tab on the first page
// viewed, so moving between pages before opening the pop-up keeps the ad's values; later pages never overwrite it.
(function () {
    try {
        if (sessionStorage.getItem('mercuri_first_touch')) return;
        const q = new URLSearchParams(location.search);
        const touch = { landing_page: location.href };
        ['utm_source', 'utm_medium', 'utm_campaign', 'utm_content', 'utm_term', 'fbclid'].forEach(function (k) {
            if (q.get(k)) touch[k] = q.get(k);
        });
        sessionStorage.setItem('mercuri_first_touch', JSON.stringify(touch));
    } catch (e) {} // storage blocked (private mode, settings): the form still sends, without attribution
})();

// Hero phone: replays the lock-screen notifications (email, SMS, WhatsApp) while it is on screen. Each element shows from step
// data-show onwards, or only at step data-only (typing dots). No JS or reduced motion keeps all notifications showing.
(function () {
    const chat = document.getElementById('hero-chat');
    if (!chat || !window.matchMedia || window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
    const items = chat.querySelectorAll('[data-show], [data-only]');
    const durations = [900, 1300, 1500, 2600, 1600, 1300, 4000]; // ms on each step; the last holds all three
    let step = 0;
    let timer;
    const render = () => items.forEach((el) => {
        // A class, not the hidden attribute: Tailwind's flex utility would override [hidden].
        el.classList.toggle('hidden', el.dataset.only ? step !== +el.dataset.only : step < +el.dataset.show);
    });
    const play = () => {
        render();
        timer = setTimeout(() => { step = (step + 1) % durations.length; play(); }, durations[step]);
    };
    new IntersectionObserver(([entry]) => {
        clearTimeout(timer);
        if (entry.isIntersecting) play();
    }).observe(chat);
})();
