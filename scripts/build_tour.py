#!/usr/bin/env python3
"""Regenerate the homepage product tour (index.html, <section id="tour">): an illustrative
Mercuri app window whose sidebar and sub-tabs switch screens. Labels follow the real app
(microfrontends/apps/main). Re-run after editing:  python3 scripts/build_tour.py
ponytail: one generator writing static HTML; a component framework only if the tour grows a lot."""
import pathlib
root = pathlib.Path(__file__).resolve().parent.parent
M = "font-family: 'Geist Mono', ui-monospace, SFMono-Regular, Menlo, monospace"
MUT, BR, INK = "#5C5C5C", "#DEDEDE", "#A8420F"
lbl = lambda t, c=MUT: f'<span style="{M}; font-size: 10px; letter-spacing: 0.06em; text-transform: uppercase; color: {c}">{t}</span>'
pill = lambda t, bg="#F3F3F3", c="#0A0A0A": f'<span style="display: inline-flex; align-items: center; gap: 5px; padding: 3px 8px; border-radius: 999px; background: {bg}; color: {c}; font-size: 11px; white-space: nowrap">{t}</span>'
dot = lambda c: f'<span style="width: 6px; height: 6px; border-radius: 999px; background: {c}; flex-shrink: 0"></span>'
toggle = lambda: '<span aria-hidden="true" style="position: relative; display: inline-block; width: 30px; height: 17px; border-radius: 999px; background: #0A0A0A; flex-shrink: 0"><span style="position: absolute; top: 2px; right: 2px; width: 13px; height: 13px; border-radius: 999px; background: #FFFFFF"></span></span>'
check = '<svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="#16A34A" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 6 9 17l-5-5"/></svg>'
wa = '<svg width="12" height="12" viewBox="0 0 24 24" fill="#22C55E" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2z"/></svg>'
mail = '<svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="#0284C7" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 7-10 6L2 7"/></svg>'
sms = '<svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="#5C5C5C" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/></svg>'
btn = lambda t, dark=False: f'<span style="padding: 7px 12px; border-radius: 6px; font-weight: 500; white-space: nowrap; {"background: #0A0A0A; color: #FFFFFF" if dark else "border: 1px solid "+BR}">{t}</span>'
h4 = lambda t, sub="": f'<div style="display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 10px; margin-bottom: 16px"><span style="font-weight: 600; font-size: 16px; letter-spacing: -0.02em">{t}</span><span style="display: flex; flex-wrap: wrap; gap: 8px; align-items: center">{sub}</span></div>'
box = lambda inner, extra="": f'<div style="border: 1px solid {BR}; border-radius: 10px; padding: 14px; {extra}">{inner}</div>'
row = lambda k, v: f'<div style="display: flex; justify-content: space-between; align-items: center; gap: 10px; padding: 7px 0; border-bottom: 1px solid #EFEFEF"><span style="color: {MUT}">{k}</span><span style="font-weight: 500; text-align: right">{v}</span></div>'
bub_in = lambda t: f'<p style="margin: 0; align-self: flex-start; max-width: 85%; padding: 7px 10px; border-radius: 12px 12px 12px 3px; background: #F3F3F3">{t}</p>'
bub_ai = lambda t: f'<div style="align-self: flex-end; max-width: 88%; display: flex; flex-direction: column; align-items: flex-end; gap: 3px">{lbl("AI Assistant", INK)}<p style="margin: 0; padding: 7px 10px; border-radius: 12px 12px 3px 12px; background: #0A0A0A; color: #FFFFFF">{t}</p></div>'

def table(cols, rows):
    th = "".join(f'<th style="text-align: left; padding: 8px 10px; font-weight: 500; color: {MUT}; border-bottom: 1px solid {BR}; white-space: nowrap">{c}</th>' for c in cols)
    tr = "".join("<tr>" + "".join(f'<td style="padding: 9px 10px; border-bottom: 1px solid #EFEFEF; white-space: nowrap">{c}</td>' for c in r) + "</tr>" for r in rows)
    return f'<div style="border: 1px solid {BR}; border-radius: 10px; overflow-x: auto"><table style="width: 100%; border-collapse: collapse; font-size: 12.5px"><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>'

def subtabs(group, opts, first):
    """Clickable switcher (js in index.html toggles [data-sub="group:key"])."""
    return '<span style="display: inline-flex; flex-wrap: wrap; gap: 4px; padding: 3px; border: 1px solid ' + BR + '; border-radius: 8px; background: #FAFAFA">' + "".join(
        f'<button type="button" class="mq-sub" data-group="{group}" data-key="{k}" aria-pressed="{"true" if k == first else "false"}">{icon}{name}</button>' for k, name, icon in opts) + '</span>'
sub = lambda group, key, first, inner: f'<div data-sub="{group}:{key}"{"" if key == first else " hidden"}>{inner}</div>'

# ---------- Marketing: one campaign, three channels
summary = lambda ch, seg, tpl: (lbl("Campaign Summary") + '<div style="margin-top: 6px">' + row("Campaign Name", "Spring workshop") + row("Channel", ch) + row("Segment", seg) + row("Template", tpl) + '</div>'
    + f'<div style="margin-top: 14px; display: flex; gap: 8px">{btn("Test Campaign")}{btn("Schedule", True)}</div>')
wa_prev = f'<div style="margin-top: 10px; padding: 12px; border-radius: 10px; background: #ECE5DD"><div style="max-width: 92%; padding: 9px 11px; border-radius: 10px 10px 10px 3px; background: #FFFFFF">Spring workshop this Saturday, 10am. 3 spots left for regulars. Reply YES to book your spot.<div style="margin-top: 4px; text-align: right; font-size: 10px; color: {MUT}">10:00</div></div><div style="margin-top: 6px; max-width: 92%; padding: 7px 11px; border-radius: 8px; background: #FFFFFF; text-align: center; color: #0284C7; font-weight: 500">YES, book me in</div></div>'
sms_prev = f'<div style="margin-top: 10px; padding: 12px; border-radius: 10px; background: #F3F3F3"><div style="max-width: 92%; padding: 9px 11px; border-radius: 14px 14px 14px 4px; background: #E5E5EA">Sunrise Yoga: Spring workshop Sat 10am, 3 spots left. Reply YES to book. Reply STOP to opt out.</div><div style="margin-top: 6px; font-size: 10px; color: {MUT}">96 characters · 1 SMS</div></div>'
email_prev = (f'<div style="margin-top: 10px; border: 1px solid {BR}; border-radius: 10px; overflow: hidden">'
    f'<div style="padding: 9px 12px; border-bottom: 1px solid #EFEFEF; font-size: 12px"><div><span style="color: {MUT}">From</span> Sunrise Yoga &lt;hello@sunriseyoga.com&gt;</div><div style="margin-top: 2px"><span style="color: {MUT}">Subject</span> <b style="font-weight: 600">Spring workshop this Saturday: 3 spots left</b></div></div>'
    f'<div style="padding: 16px; background: #FAFAFA"><div style="padding: 18px; border-radius: 8px; background: #FFFFFF; border: 1px solid #EFEFEF">'
    f'<div style="height: 64px; border-radius: 6px; background: linear-gradient(135deg, #F1D5C8, #E66524); display: flex; align-items: flex-end; padding: 8px 10px; box-sizing: border-box"><span style="{M}; font-size: 10px; letter-spacing: .1em; color: #FFFFFF">SUNRISE YOGA</span></div>'
    f'<div style="margin-top: 12px; font-weight: 600; font-size: 15px; letter-spacing: -0.01em">Spring workshop, Saturday 10am</div>'
    f'<p style="margin: 6px 0 0; color: {MUT}">Hi Maya, we’re running a 90-minute spring flow for regulars. There are 3 spots left.</p>'
    f'<div style="margin-top: 12px"><span style="display: inline-block; padding: 8px 14px; border-radius: 6px; background: #0A0A0A; color: #FFFFFF; font-weight: 500">Book your spot</span></div>'
    f'<p style="margin: 14px 0 0; font-size: 10.5px; color: #9A9A9A">You’re receiving this because you’re a Sunrise Yoga member. Unsubscribe</p></div></div></div>')
CH = [("whatsapp", "WhatsApp", wa), ("sms", "SMS", sms), ("email", "Email", mail)]
camp = {"whatsapp": (f'<span style="display: inline-flex; align-items: center; gap: 5px">{wa}WhatsApp</span>', "Yoga regulars · 312", "spring_workshop_v2", "Template preview", wa_prev),
        "sms": (f'<span style="display: inline-flex; align-items: center; gap: 5px">{sms}SMS</span>', "Yoga regulars · 312", "spring_workshop_sms", "SMS preview", sms_prev),
        "email": (f'<span style="display: inline-flex; align-items: center; gap: 5px">{mail}Email</span>', "Yoga regulars · 298", "Spring workshop email", "Email preview", email_prev)}
mains = {}
mains["campaigns"] = (h4("Campaign Review", subtabs("camp", CH, "whatsapp") + pill("Scheduled · Tue 10:00 AM", "#F1D5C8", "#3D1A06"))
    + "".join(sub("camp", k, "whatsapp", '<div style="display: flex; flex-wrap: wrap; gap: 16px">' + box(summary(c, s, t), "flex: 1 1 240px") + box(lbl(pl) + pv, "flex: 1 1 260px") + '</div>') for k, (c, s, t, pl, pv) in camp.items()))

# ---------- Conversations: WhatsApp thread or an email thread
def convo(name, ch, msg, t, key=None, on=False):
    tagname = "button" if key else "div"
    attrs = f' type="button" class="mq-sub mq-convo" data-group="inbox" data-key="{key}" aria-pressed="{"true" if on else "false"}"' if key else ''
    return (f'<{tagname}{attrs} style="display: flex; flex-direction: column; gap: 2px; width: 100%; padding: 10px; border: 0; border-radius: 8px; text-align: left; font: inherit; color: inherit; background: transparent{"; cursor: pointer" if key else "; opacity: .6"}">'
            f'<span style="display: flex; justify-content: space-between; gap: 8px"><span style="font-weight: 500">{name}</span><span style="font-size: 11px; color: {MUT}">{t}</span></span>'
            f'<span style="display: flex; align-items: center; gap: 6px; min-width: 0">{lbl(ch)}<span style="color: {MUT}; white-space: nowrap; overflow: hidden; text-overflow: ellipsis">{msg}</span></span></{tagname}>')
def thread(head_icon, name, body, foot):
    return (f'<div style="border: 1px solid {BR}; border-radius: 10px; display: flex; flex-direction: column; height: 100%">'
            f'<div style="padding: 10px 14px; border-bottom: 1px solid {BR}; display: flex; align-items: center; justify-content: space-between; gap: 10px"><span style="display: inline-flex; align-items: center; gap: 6px; font-weight: 600">{head_icon}{name}</span><span style="display: inline-flex; align-items: center; gap: 8px; color: {MUT}; font-size: 12px">AI Responses {toggle()}</span></div>'
            f'<div style="flex: 1; padding: 14px; display: flex; flex-direction: column; justify-content: flex-end; gap: 8px; background: #FCFCFC">{body}</div>'
            f'<div style="padding: 10px 14px; border-top: 1px solid {BR}; color: {MUT}">{foot}</div></div>')
email_msg = lambda who, addr, when, text, ai=False: (f'<div style="border: 1px solid {"#0A0A0A" if ai else BR}; border-radius: 8px; background: #FFFFFF; overflow: hidden">'
    f'<div style="padding: 8px 12px; border-bottom: 1px solid #EFEFEF; display: flex; justify-content: space-between; gap: 8px; font-size: 12px"><span><b style="font-weight: 600">{who}</b> <span style="color: {MUT}">&lt;{addr}&gt;</span></span><span style="color: {MUT}">{when}</span></div>'
    + (f'<div style="padding: 6px 12px 0">{lbl("AI Assistant", INK)}</div>' if ai else '') + f'<p style="margin: 0; padding: 8px 12px 10px">{text}</p></div>')
wa_thread = thread(wa, "Maya R.", bub_in("Hi! Is the spring workshop OK for beginners?") + bub_ai("Absolutely, it’s built for beginners. Want me to book you for Saturday 10am?") + bub_in("Yes please, Saturday works!") + bub_ai("Done ✓ You’re booked. I’ll send a reminder the night before."), "Reply yourself at any time…")
em_thread = thread(mail, "Priya S. · Re: Saturday slot",
    f'<div style="font-weight: 600; font-size: 14px">Re: Do you have a slot this Saturday?</div>'
    + email_msg("Priya S.", "priya.s@…", "8:51 AM", "Hi, do you have a slot for a private session this Saturday morning? Weekday evenings are hard for me.")
    + email_msg("Sunrise Yoga", "hello@sunriseyoga.com", "8:52 AM", "Hi Priya, yes: Saturday at 9:00 or 11:30 with Lena. Reply with the time that suits you and I’ll book it.", ai=True),
    "Reply by email, or let the AI answer…")
mains["inbox"] = ('<div style="display: flex; flex-wrap: wrap; gap: 16px">'
    + '<div style="flex: 1 1 200px; min-width: 0; display: flex; flex-direction: column; gap: 2px">' + h4("Conversations")
    + convo("Maya R.", "WhatsApp", "Yes please, Saturday works!", "10:04", "whatsapp", True) + convo("Priya S.", "Email", "Do you have a slot this Saturday?", "8:51", "email")
    + convo("Jordan K.", "SMS", "Can I move my 4:15 to Friday?", "Mon") + convo("Omar K.", "WhatsApp", "Thanks, see you then", "Sun") + '</div>'
    + '<div style="flex: 2 1 300px; min-width: 0">' + sub("inbox", "whatsapp", "whatsapp", wa_thread) + sub("inbox", "email", "whatsapp", em_thread) + '</div></div>')

fnode = lambda kind, t, c="#FFFFFF", w="220px": f'<div style="width: {w}; max-width: 100%; padding: 10px 12px; border: 1px solid {BR}; border-radius: 10px; background: {c}; box-shadow: 0 6px 14px -12px rgba(10,10,10,.4)">{lbl(kind)}<div style="margin-top: 3px; font-weight: 500">{t}</div></div>'
vline = '<div style="width: 1px; height: 18px; margin: 0 auto; background: #CFCFCF"></div>'
mains["flows"] = (h4("Booking follow-up", pill(dot("#16A34A") + "Live"))
    + '<div style="padding: 18px; border-radius: 10px; background-color: #FAFAFA; background-image: radial-gradient(#DEDEDE 1px, transparent 1px); background-size: 16px 16px; display: flex; flex-direction: column; align-items: center">'
    + fnode("Trigger", "Wix booking confirmed") + vline + fnode("Condition", "Is this a new client?") + vline
    + f'<div style="display: flex; flex-wrap: wrap; justify-content: center; gap: 12px">{fnode("Yes · Email", "Welcome + intake form", "#F0F9FF", "190px")}{fnode("No · WhatsApp", "You’re booked, see you then", "#FFFFFF", "190px")}</div>'
    + vline + fnode("Wait", "1 day before the visit") + vline + fnode("WhatsApp", "Reminder: see you tomorrow", "#FBF6F3") + '</div>')
kb = lambda u: f'<div style="display: flex; align-items: center; justify-content: space-between; gap: 8px; padding: 7px 0; border-bottom: 1px solid #EFEFEF"><span style="{M}; font-size: 11.5px; overflow: hidden; text-overflow: ellipsis; white-space: nowrap">{u}</span><span style="display: inline-flex; align-items: center; gap: 4px; color: #16A34A; font-size: 11px">{check}Synced</span></div>'
mains["assistant"] = (h4("Sunrise Yoga assistant", f'<span style="display: inline-flex; align-items: center; gap: 8px; color: {MUT}; font-size: 12px">Agent Enabled {toggle()}</span>')
    + '<div style="display: flex; flex-wrap: wrap; gap: 16px">'
    + '<div style="flex: 1 1 260px; min-width: 0; display: flex; flex-direction: column; gap: 14px">'
    + box(lbl("Basic Information") + '<div style="margin-top: 6px">' + row("Use case", "Answer questions and book classes") + row("Introduces itself as", "Sunrise Yoga’s assistant") + row("Channels", pill(wa + "WhatsApp") + " " + pill("SMS") + " " + pill(mail + "Email")) + '</div>')
    + box(lbl("Knowledge Base") + '<div style="margin-top: 6px">' + kb("sunriseyoga.com/classes") + kb("sunriseyoga.com/pricing") + kb("sunriseyoga.com/faq") + '</div>') + '</div>'
    + box(lbl("Verify the agent responds correctly") + f'<div style="margin-top: 10px; display: flex; flex-direction: column; gap: 8px">{bub_in("Do you have parking?")}{bub_ai("Yes, free parking behind the studio. Arrive 10 minutes early for your first class.")}</div><div style="margin-top: 12px; padding: 8px 10px; border: 1px solid {BR}; border-radius: 8px; color: {MUT}">Send a message to the agent</div>', "flex: 1 1 240px; display: flex; flex-direction: column")
    + '</div>')
gs = lambda title, body, done: box(f'<div style="display: flex; justify-content: space-between; gap: 8px"><span style="font-weight: 500">{title}</span>{pill(check + "Done", "#F0FDF4", "#15803D") if done else pill("To do")}</div><div style="margin-top: 6px; color: {MUT}">{body}</div>', "flex: 1 1 200px")
mains["start"] = (h4("Getting Started", pill(dot("#16A34A") + "Set up with the Mercuri team"))
    + '<div style="display: flex; flex-wrap: wrap; gap: 12px">'
    + gs("WhatsApp Onboarding", "Your WhatsApp Business number, connected by QR code.", True)
    + gs("SMS Onboarding", "An SMS number for texts in the US, UK, Canada or Australia.", True)
    + gs("Email", "Campaigns and automatic emails, sent in your business name.", True)
    + gs("Create Template", "Confirmation, reminder and campaign messages, approved by Meta.", True)
    + gs("Manage Contacts", "Clients synced from Wix Bookings or imported by CSV.", True)
    + gs("Invite Team Members", "Front desk and teachers reply from the same inbox.", False) + '</div>')
tag = lambda t: pill(t, "#F1D5C8", "#3D1A06")
mains["contacts"] = (h4("Contacts", pill(dot("#16A34A") + "Syncing Contacts · Wix") + btn("Import Contacts") + btn("Create Contact", True))
    + table(["Name", "Phone", "Email", "Mercuri Lists", "Created Date"], [
        ["Maya R.", "+1 512 •••• 0142", "maya.r@…", tag("Yoga regulars"), "Nov 18"], ["Jordan K.", "+1 512 •••• 0388", "jordan.k@…", tag("New client"), "Nov 17"],
        ["Priya S.", "+1 737 •••• 0915", "priya.s@…", tag("Yoga regulars"), "Nov 12"], ["Omar K.", "+1 512 •••• 0571", "omar.k@…", tag("Lapsed 60+ days"), "Sep 02"],
        ["Lena W.", "+1 737 •••• 0264", "lena.w@…", tag("Intro pack"), "Aug 21"]]))
st = lambda t: {"APPROVED": pill("APPROVED", "#F0FDF4", "#15803D"), "PENDING": pill("PENDING", "#FEF9C3", "#854D0E"), "Active": pill("Active", "#F0FDF4", "#15803D"), "Draft": pill("Draft")}[t]
TPL = [("whatsapp", "WhatsApp Templates", wa), ("sms", "SMS Templates", sms), ("email", "Email Templates", mail)]
mains["templates"] = (h4("Templates", btn("Use Standard Templates") + btn("Create Custom Template", True))
    + f'<div style="margin-bottom: 12px">{subtabs("tpl", TPL, "whatsapp")}</div>'
    + sub("tpl", "whatsapp", "whatsapp", table(["Name", "Category", "Language", "Status"], [["booking_confirmation", "UTILITY", "English", st("APPROVED")], ["booking_reminder", "UTILITY", "English", st("APPROVED")],
        ["spring_workshop_v2", "MARKETING", "English", st("APPROVED")], ["review_request", "MARKETING", "English", st("APPROVED")], ["intro_pack_offer", "MARKETING", "English", st("PENDING")]]))
    + sub("tpl", "sms", "whatsapp", table(["Name", "Message", "Status"], [["booking_reminder_sms", "Sunrise Yoga: see you tomorrow at {{time}}…", st("Active")],
        ["spring_workshop_sms", "Spring workshop Sat 10am, 3 spots left…", st("Active")], ["review_request_sms", "Thanks for coming! Mind leaving a review…", st("Active")]]))
    + sub("tpl", "email", "whatsapp", table(["Name", "Subject line", "Status"], [["Welcome + intake form", "Welcome to Sunrise Yoga, {{first_name}}", st("Active")],
        ["Spring workshop email", "Spring workshop this Saturday: 3 spots left", st("Active")], ["Monthly newsletter", "What’s on at the studio in December", st("Draft")],
        ["We miss you", "Your mat misses you, {{first_name}}", st("Active")]])))
ms = lambda t: {"read": pill("read", "#F0FDF4", "#15803D"), "delivered": pill("delivered"), "opened": pill("opened", "#F0F9FF", "#0369A1"), "failed": pill("failed", "#FEE2E2", "#991B1B")}[t]
mains["logs"] = (h4("Message Logs", pill("All message types") + pill("Time Range · Last 7 days") + btn("Export Logs"))
    + table(["Date", "To", "Channel", "Message", "Status"], [["Nov 22, 6:00 PM", "+1 512 •••• 0142", "WhatsApp", "booking_reminder", ms("read")],
        ["Nov 22, 10:04 AM", "+1 512 •••• 0142", "WhatsApp", "AI reply", ms("read")], ["Nov 22, 8:52 AM", "priya.s@…", "Email", "AI reply", ms("opened")],
        ["Nov 21, 7:15 PM", "+1 737 •••• 0915", "SMS", "review_request", ms("delivered")], ["Nov 21, 10:00 AM", "298 contacts", "Email", "Spring workshop email", ms("delivered")],
        ["Nov 20, 4:30 PM", "+1 737 •••• 0264", "SMS", "booking_confirmation", ms("failed")]]))

items = [("start", "Getting Started", "overview", "Connect WhatsApp, SMS and email once. We do it with you on the setup call."),
         ("inbox", "Conversations", "conversations", "Every reply in one place, WhatsApp, SMS and email. The AI answers and books; you step in any time."),
         ("contacts", "Contacts", "contacts", "Your clients, synced from Wix Bookings or imported, with the lists campaigns go to."),
         ("campaigns", "Marketing", "marketing/create-campaign", "Send the right offer to the right clients, on WhatsApp, SMS or email."),
         ("flows", "Flows", "flows/edit", "Confirmations, reminders and follow-ups that run on every booking."),
         ("assistant", "AI Assistants", "ai-assistants", "Learns your classes, prices and policies, and answers in your voice."),
         ("templates", "Templates", "templates", "Your WhatsApp, SMS and email messages, ready for campaigns and flows."),
         ("logs", "Message Logs", "messagelogs", "See every message that went out, and whether it was delivered, read or opened.")]
def sidebar(active):
    out = ['<div style="padding: 10px 8px; display: flex; align-items: center; gap: 8px; font-weight: 600; font-size: 13px"><img src="assets/images/mercuri-logo-64px.webp" alt="" width="18" height="18">Sunrise Yoga</div>']
    for k, name, _, _ in items:
        on = k == active
        out.append(f'<button type="button" class="mq-tour-item mq-tour-nav" data-tour="{k}" aria-pressed="{"true" if on else "false"}" style="display: block; width: 100%; text-align: left; font-family: inherit; color: {"#0A0A0A" if on else MUT}; cursor: pointer; padding: 7px 10px; border-radius: 6px; font-size: 12.5px; border: 1px solid {BR if on else "transparent"}; background-color: {"#FFFFFF" if on else "transparent"};{" font-weight: 500;" if on else ""}">{name}</button>')
    return f'<div class="mq-tour-side" style="width: 168px; flex-shrink: 0; padding: 8px; border-right: 1px solid {BR}; background: #FAFAFA; display: flex; flex-direction: column; gap: 2px">' + "".join(out) + '</div>'
dots = "".join(f'<span style="width: 9px; height: 9px; border-radius: 999px; background: {BR}"></span>' for _ in range(3))
appwin = lambda k, crumb: (f'<div style="background: #FFFFFF; border: 1px solid {BR}; border-radius: 12px; overflow: hidden; text-align: left; font-size: 13px; line-height: 1.45; box-shadow: 0 40px 80px -48px rgba(10,10,10,0.45)">'
    f'<div style="display: flex; align-items: center; gap: 10px; padding: 10px 14px; border-bottom: 1px solid {BR}; background: #FAFAFA"><span style="display: flex; gap: 5px">{dots}</span><span style="margin-left: 8px; padding: 3px 12px; border-radius: 6px; background: #FFFFFF; border: 1px solid {BR}; {M}; font-size: 11px; color: {MUT}; white-space: nowrap; overflow: hidden; text-overflow: ellipsis">client.mercuri.cx/dashboard/{crumb}</span></div>'
    f'<div class="mq-tour-body" style="display: flex; min-height: 440px">{sidebar(k)}<div style="flex: 1; min-width: 0; padding: clamp(14px, 2vw, 24px)">{mains[k]}</div></div></div>')
panels = "".join(f'<div id="tour-{k}" class="mq-tour-panel"{"" if k == "campaigns" else " hidden"}><p style="margin: 0 0 18px; font-size: clamp(16px, 1.3vw, 18px); color: {MUT}">{d}</p>{appwin(k, c)}</div>' for k, _, c, d in items)

p = root / "index.html"; s = p.read_text()
a = s.index('<section id="tour"'); i = s.index('<div id="tour-', a); j = s.index('<p style="margin: 14px 0 0;', a)
s = s[:i] + panels + "\n" + s[j:]
css = '.mq-sub{display:inline-flex;align-items:center;gap:5px;padding:4px 10px;border:0;border-radius:6px;background:transparent;color:#5C5C5C;font:inherit;font-size:12px;cursor:pointer}.mq-sub:hover{color:#0A0A0A}.mq-sub[aria-pressed="true"]{background:#FFFFFF;color:#0A0A0A;box-shadow:0 0 0 1px #DEDEDE}.mq-convo[aria-pressed="true"]{background:#F3F3F3;box-shadow:none}.mq-convo{padding:10px !important}'
if '.mq-sub{' not in s:
    s = s.replace('.mq-tour-nav:hover{', css + '\n.mq-tour-nav:hover{', 1)
p.write_text(s)
print("tour rebuilt:", len(items), "screens")
