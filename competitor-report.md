# Aftercare Messaging Agent — Competitor Report

**Prepared by:** Greg ⚡
**Date:** 2026-01-26
**For:** Aidan Berry

---

## TL;DR

There is **one direct competitor** (Easy Aftercare) and several **indirect competitors** that include aftercare messaging as a minor feature within larger platforms. The market is NOT crowded — this is wide open compared to the RE marketing space.

---

## Direct Competitor

### 🔴 Easy Aftercare (easyaftercare.com)

**What they do:** Exactly the idea from IdeaBrowser — automated SMS aftercare sequences triggered by procedures.

| Detail | Info |
|--------|------|
| **Focus** | Post-procedure patient education via automated texts |
| **Target** | Med spas, outpatient clinics, oral surgeons, ophthalmologists, ambulatory surgery centers, vets |
| **Tech** | Proprietary "Advanced Decision-Making Engine" (ML), HIPAA compliant, Zapier integrations |
| **Integrations** | Boulevard, Zenoti (via Zapier) |
| **Features** | Pre-built templates, drag-and-drop journey builder, embedded video, AI content generation, comorbidity-aware |
| **Compliance** | HIPAA, GDPR, A2P 10DLC certified |
| **Pricing** | Not publicly listed (demo required). Per-patient model — only charged for active patients. 12-month contract required. |
| **Strengths** | Comprehensive, HIPAA compliant, ML-powered personalization, video content |
| **Weaknesses** | Feels enterprise-heavy. 12-month contract is a barrier. No transparent pricing. Probably expensive. |

**Key insight:** Easy Aftercare is aimed at **medical/clinical** settings. Their HIPAA compliance, ICD-10 coding, and ML engine suggest they're targeting larger clinics and hospitals. This creates an opening for something **simpler and cheaper** aimed at solo injectors, tattoo artists, and small med spas.

---

## Indirect Competitors (Aftercare as a Feature)

These are **full clinic management platforms** that include aftercare as one small feature among many:

### Med Spa Platforms

| Platform | Aftercare Feature | Pricing | Notes |
|----------|------------------|---------|-------|
| **Pabau** | Automated pre/aftercare emails, template library | ~$60-200/mo (est.) | Full clinic management suite. Aftercare is a secondary feature. |
| **Zenoti** | Automated pre/post-care communication | Enterprise pricing | Very large platform. Overkill for small studios. |
| **Phorest** | Send care instructions at booking or completion | ~$100+/mo | Salon/med spa focused. Aftercare via dot phrasing. |
| **Nextech** | Patient portal with pre/post-care instructions | Enterprise | EMR platform. Medical-grade. |
| **OptiMantra** | Automated text reminders + post-care | ~$100+/mo | EMR system. Up to 1500 texts/month. |

### Tattoo Studio Platforms

| Platform | Aftercare Feature | Pricing | Notes |
|----------|------------------|---------|-------|
| **Misfit Tattoo** | Auto-sends pre-care + aftercare instructions | $0.02/outgoing SMS | Tattoo-specific. Includes scheduling, waivers, reviews. |
| **GlossGenius** | CRM with automated SMS, aftercare data | ~$25-50/mo | Broad beauty platform. Not tattoo-specific. |
| **Square (Beauty)** | Automated email/text campaigns | Processing fees | General POS system with beauty add-ons. |

### General SMS Platforms

| Platform | Relevance | Notes |
|----------|-----------|-------|
| **CompleteSMS** | SMS for tattoo/piercing studios | General SMS tool, not procedure-specific |
| **Textellent** | Healthcare SMS | Broad platform, not aftercare-specific |

---

## Competitive Analysis

### Where the Gap Is

```
                    Simple                      Complex
                    ┌────────────────────────────────┐
         Cheap      │                                │
                    │  ★ YOUR OPPORTUNITY ★          │
                    │  Simple, cheap, focused         │
                    │  on aftercare ONLY             │
                    │                                │
                    │     Misfit                      │
                    │     GlossGenius                 │
                    │                                │
                    │                                │
                    │         Pabau                   │
                    │         Phorest                 │
                    │                                │
         Expensive  │                                │
                    │              Zenoti             │
                    │              Easy Aftercare     │
                    │              Nextech            │
                    └────────────────────────────────┘
```

**The gap:** A **simple, affordable, aftercare-focused tool** for solo injectors and small tattoo studios who:
- Don't want a $200+/mo full clinic management system
- Don't need HIPAA compliance (cosmetic/tattoo, not clinical)
- Want to set it up in 5 minutes, not attend 6 onboarding sessions
- Just need: "text my clients aftercare instructions on a schedule"

---

## Differentiation Strategy

### Your Angle vs Easy Aftercare

| Factor | Easy Aftercare | Your Product |
|--------|---------------|--------------|
| Target | Medical clinics, hospitals | Solo injectors, tattoo studios, small med spas |
| Complexity | ML engine, ICD-10 coding, HIPAA | Simple sequences, no medical jargon |
| Onboarding | Demo required, 6 live sessions/week | Self-serve, 5-min setup |
| Contract | 12-month minimum | Monthly, cancel anytime |
| Pricing | Hidden (probably $200+/mo) | $49-99/mo, transparent |
| Compliance | Full HIPAA, GDPR, DPF | Basic compliance (non-clinical use) |
| Templates | Clinical, medical-grade | Friendly, conversational, designed for cosmetic/tattoo |

### Your Wedge

> **"Aftercare texts for cosmetic & tattoo studios. Set up in 5 minutes. $49/month."**

Start with:
1. Botox / Filler
2. Microblading
3. Tattoos
4. Laser treatments
5. Hair transplants (you know this one personally!)

---

## Market Validation Signals

### Where to Find Customers

| Channel | Signal |
|---------|--------|
| **Reddit r/tattooadvice** | 1.4M members discussing aftercare |
| **Facebook "Tattoo Talk"** | 200+ comments/post — artists complaining about non-compliant clients |
| **YouTube "JustINKD"** | 3.5M views on aftercare tutorials |
| **Facebook aesthetics groups** | Injectors venting about clients not following instructions |
| **Instagram #aftercare** | Active community sharing aftercare tips |

### Pain Signals from the Web

- "Clients don't follow paper instructions"
- "I'm tired of answering the same aftercare questions at 11pm"
- "Got a 1-star review because client didn't know swelling was normal"
- "Paper instructions end up in the trash"

---

## Risk Assessment

| Risk | Severity | Mitigation |
|------|----------|------------|
| Easy Aftercare already exists | Medium | They're positioned for medical/enterprise. You go small/simple/cheap. |
| Full platforms add better aftercare | Low | Feature in a suite ≠ dedicated tool. Different buyer. |
| SMS costs eat margins | Low | At $49/mo, ~100 texts per client, costs ~$2/client in SMS. Plenty of margin. |
| HIPAA requirements | Medium | Stay in cosmetic/tattoo (non-clinical). Add HIPAA tier later if needed. |
| Low switching cost | Medium | Add integrations + reviews feature to increase stickiness. |

---

## Recommended MVP Features

### Must Have (V1)
- [ ] Dashboard to set up procedure types + message sequences
- [ ] SMS delivery via Twilio
- [ ] Pre-built templates for 5 procedures
- [ ] Manual trigger: enter client name + phone + procedure → go
- [ ] "Something's wrong" button in texts → routes to practitioner

### Nice to Have (V1.1)
- [ ] Booking system integration (Calendly, Vagaro, Acuity)
- [ ] Auto-trigger when appointment marked complete
- [ ] Review request at end of sequence (link to Google/Yelp)

### Future (V2)
- [ ] Photo check-in: client sends photo, AI assesses healing
- [ ] Multi-language support
- [ ] Client portal
- [ ] HIPAA compliant tier for medical use

---

## Verdict

**This market is way more open than RE marketing.** Easy Aftercare is the only real competitor, and they're positioned for enterprise medical — not for a solo tattoo artist in Brooklyn or a 2-person Botox clinic in Denver.

**You have a clear lane:**
- Simpler
- Cheaper
- Self-serve
- Designed for cosmetic + tattoo (not medical)
- Personal experience as a differentiator

**Recommendation: Pursue this as primary project.** 🟢

---

#aftercare #competitor-research #business
