"""
Pre-built aftercare message sequences for common procedures.
These are loaded when a practitioner first signs up.
"""

DEFAULT_SEQUENCES = {
    "Botox": {
        "description": "Botox injection aftercare sequence",
        "messages": [
            {
                "delay_hours": 0.5,
                "message": "Hi {client_name}! 💉 Thanks for coming in today. Quick reminders for the next few hours:\n\n• Stay upright for 4 hours\n• Don't touch or rub the treated area\n• Avoid strenuous exercise today\n\nReply HELP if anything feels off.",
                "panic_button": True
            },
            {
                "delay_hours": 24,
                "message": "Hey {client_name}, day 1 check-in! 👋\n\nYou might notice some mild redness or small bumps at injection sites — this is totally normal and usually fades within 24-48 hours.\n\n• Continue avoiding intense exercise\n• Don't lie face-down\n• Skip facials or facial massages for 2 weeks\n\nReply HELP if you have concerns.",
                "panic_button": True
            },
            {
                "delay_hours": 72,
                "message": "Day 3 update! 🌟\n\nYou might start seeing initial results, but full effects take 7-14 days. Be patient!\n\n• You can resume normal exercise\n• Still avoid rubbing the treated area\n• No saunas or hot tubs for another few days\n\nNoticing anything unexpected? Reply HELP.",
                "panic_button": True
            },
            {
                "delay_hours": 336,
                "message": "Hey {client_name}! It's been 2 weeks — your Botox should be fully settled now. 🎉\n\nResults typically last 3-4 months. Want to stay on track? Book your next appointment!\n\nHow are you feeling about your results? We'd love to hear — reply with a quick note or leave us a Google review: {review_link}",
                "panic_button": False
            }
        ]
    },
    "Dermal Filler": {
        "description": "Lip filler / dermal filler aftercare sequence",
        "messages": [
            {
                "delay_hours": 0.5,
                "message": "Hi {client_name}! Thanks for your filler appointment today. ✨\n\nFor the next 24 hours:\n• Apply ice (10 min on, 10 min off) to reduce swelling\n• Avoid touching or pressing the treated area\n• Skip alcohol and blood thinners\n• Stay hydrated!\n\nReply HELP if anything feels concerning.",
                "panic_button": True
            },
            {
                "delay_hours": 24,
                "message": "Day 1 check-in! 👋\n\nSwelling and mild bruising are completely normal. The area may feel firm or lumpy — this is expected and will smooth out over the next 1-2 weeks.\n\n• Continue icing if swollen\n• Avoid intense exercise for 48 hours\n• Sleep with your head slightly elevated tonight\n\nReply HELP if anything concerns you.",
                "panic_button": True
            },
            {
                "delay_hours": 72,
                "message": "Day 3 — swelling typically peaks today or tomorrow. 📋\n\nDon't panic! What you see now is NOT the final result. The filler needs 2 weeks to fully settle.\n\n• Swelling is normal\n• Asymmetry is normal (one side often swells more)\n• Bruising may look worse before it gets better\n\nHang tight — it gets better from here! Reply HELP for any concerns.",
                "panic_button": True
            },
            {
                "delay_hours": 168,
                "message": "One week in! 🎉 Swelling should be significantly reduced. You're starting to see closer to your final result.\n\n• You can resume all normal activities\n• Gentle facial massage is OK now\n• Stay hydrated — filler loves water!\n\nHow's everything looking? Reply HELP if needed.",
                "panic_button": True
            },
            {
                "delay_hours": 336,
                "message": "Hey {client_name}! 2 weeks post-filler — your results are settled! ✨\n\nFiller typically lasts 6-18 months depending on the area and product used. \n\nLoving your results? We'd appreciate a quick Google review: {review_link}\n\nReady to book your next appointment? Just reply or give us a call!",
                "panic_button": False
            }
        ]
    },
    "Microblading": {
        "description": "Microblading / brow tattoo aftercare sequence",
        "messages": [
            {
                "delay_hours": 1,
                "message": "Hi {client_name}! Your new brows are looking amazing! 😍\n\nFor the first 24 hours:\n• Gently blot the area every 30 min with a clean tissue\n• Keep them completely dry\n• Don't touch with dirty hands\n• Avoid sweating\n\nReply HELP if anything seems off.",
                "panic_button": True
            },
            {
                "delay_hours": 24,
                "message": "Day 1 brow check! 👋\n\nYour brows may look darker than expected — this is normal! They'll lighten 30-50% as they heal.\n\n• Start applying the aftercare ointment (thin layer, 2-3x daily)\n• Keep them dry — no direct water on brows\n• Avoid makeup on the area\n\nReply HELP with any concerns.",
                "panic_button": True
            },
            {
                "delay_hours": 96,
                "message": "Days 3-5: The flaking/scabbing phase begins! 🦋\n\nDO NOT pick or scratch the flakes — let them fall off naturally. Picking can pull out pigment and create patches.\n\n• Continue thin layer of aftercare ointment\n• Still no water directly on brows\n• Itching is normal — resist the urge!\n\nReply HELP if you have concerns.",
                "panic_button": True
            },
            {
                "delay_hours": 168,
                "message": "Week 1! Your brows might look lighter or patchy as scabs fall off — this is completely normal. 👍\n\nThe color will come back as the skin heals underneath.\n\n• Continue aftercare ointment\n• You can gently wash your face now (avoid scrubbing brows)\n• No swimming, saunas, or excessive sweating yet\n\nPatience! The best results show at week 4-6.",
                "panic_button": True
            },
            {
                "delay_hours": 672,
                "message": "4 weeks post-microblading! 🎉\n\nYour brows are mostly healed. The true color is emerging now. Some areas may need a touch-up — that's completely normal and included in most packages.\n\nReady to schedule your touch-up? Reply or give us a call!\n\nLove your brows? A Google review means the world to us: {review_link}",
                "panic_button": False
            }
        ]
    },
    "Tattoo": {
        "description": "Tattoo aftercare sequence",
        "messages": [
            {
                "delay_hours": 2,
                "message": "Hey {client_name}! 🎨 Your new tattoo is looking sick!\n\nFor tonight:\n• Leave the wrap/bandage on for 2-4 hours (or as instructed)\n• When you remove it, gently wash with lukewarm water and fragrance-free soap\n• Pat dry — don't rub\n• Apply a thin layer of unscented moisturizer\n\nReply HELP if anything seems wrong.",
                "panic_button": True
            },
            {
                "delay_hours": 24,
                "message": "Day 1 tattoo check! 👋\n\nYour tattoo might be red, swollen, or oozing a little — totally normal.\n\n• Wash gently 2-3 times a day\n• Apply thin layer of unscented lotion after washing\n• Wear loose clothing over the area\n• NO swimming, baths, or soaking\n\nReply HELP if you see signs of infection (excessive redness, hot to touch, pus).",
                "panic_button": True
            },
            {
                "delay_hours": 72,
                "message": "Day 3 — the itchy phase begins! 😬\n\nDO NOT scratch or pick at your tattoo. Itching means it's healing.\n\n• Continue washing + moisturizing\n• Tap or slap the area gently if it itches\n• Keep it out of direct sunlight\n• Still no swimming or soaking\n\nReply HELP for concerns.",
                "panic_button": True
            },
            {
                "delay_hours": 168,
                "message": "One week in! 🎉 Your tattoo may be peeling or flaking — this is normal!\n\n• Let flakes fall off naturally\n• Switch to unscented lotion if you haven't already\n• You can resume light exercise\n• Still avoid sun, swimming, and soaking for another week\n\nLooking good? Tag us in your healed tattoo pics! 📸",
                "panic_button": True
            },
            {
                "delay_hours": 336,
                "message": "2 weeks! Your tattoo should be mostly healed on the surface. 🙌\n\nFull healing takes 4-6 weeks underneath. Continue moisturizing daily and always use SPF on your tattoo when in the sun.\n\nLove your ink? Leave us a Google review: {review_link}\n\nReady for your next piece? We'd love to see you again! 🎨",
                "panic_button": False
            }
        ]
    },
    "Laser Treatment": {
        "description": "Laser hair removal / skin treatment aftercare sequence",
        "messages": [
            {
                "delay_hours": 0.5,
                "message": "Hi {client_name}! Thanks for your laser session today. ⚡\n\nFor the next 24-48 hours:\n• Apply aloe vera or cool compress to treated area\n• Avoid hot showers, saunas, and exercise\n• Don't scratch or pick at the area\n• Wear loose, breathable clothing\n\nReply HELP if anything feels concerning.",
                "panic_button": True
            },
            {
                "delay_hours": 24,
                "message": "Day 1 post-laser! 👋\n\nMild redness, swelling, or a sunburn-like sensation is normal and should fade within 1-3 days.\n\n• Continue aloe vera or gentle moisturizer\n• Avoid direct sun — wear SPF 30+ if going outside\n• Don't use harsh products (retinol, AHA/BHA) on the area\n• No waxing or plucking between sessions\n\nReply HELP for any concerns.",
                "panic_button": True
            },
            {
                "delay_hours": 72,
                "message": "Day 3 check-in! Redness should be fading. 🌟\n\n• You can resume normal activities\n• Continue SPF daily on treated areas\n• Hair may appear to \"grow\" — this is actually dead hair pushing out. It'll shed over 1-3 weeks.\n• Gently exfoliate in a week to help shedding\n\nReply HELP if needed.",
                "panic_button": True
            },
            {
                "delay_hours": 336,
                "message": "2 weeks post-treatment! ✨\n\nYou should notice hair shedding from the treated area. Results improve with each session — most people need 6-8 sessions for best results.\n\nTime to book your next session! Recommended interval: 4-6 weeks.\n\nHappy with your progress? We'd love a Google review: {review_link}",
                "panic_button": False
            }
        ]
    },
    "Hair Transplant": {
        "description": "Hair transplant (FUE/FUT) aftercare sequence",
        "messages": [
            {
                "delay_hours": 1,
                "message": "Hi {client_name}! Your transplant went great. 💪\n\nCritical first 48 hours:\n• Sleep with head elevated (45°) on your back\n• Don't touch, scratch, or rub the grafts\n• Avoid bending over\n• Take prescribed medications as directed\n• Swelling may start tomorrow — it's normal\n\nReply HELP immediately if you have excessive bleeding or severe pain.",
                "panic_button": True
            },
            {
                "delay_hours": 24,
                "message": "Day 1 post-transplant! 👋\n\nSwelling around the forehead is normal and may increase over the next 2-3 days.\n\n• Continue sleeping elevated\n• You may start the saline spray as instructed\n• NO washing the transplant area yet\n• Avoid alcohol, smoking, and blood thinners\n• Ice your forehead (not the grafts) to reduce swelling\n\nReply HELP for concerns.",
                "panic_button": True
            },
            {
                "delay_hours": 72,
                "message": "Day 3 — swelling peaks around now. 📋\n\nIt may move down to your eyes/face. This looks alarming but is totally normal and resolves in 2-3 days.\n\n• Continue saline spray\n• First gentle wash may be today (follow your clinic's specific instructions)\n• Still no vigorous activity\n• Scabbing is beginning — DO NOT pick\n\nReply HELP if anything seems abnormal.",
                "panic_button": True
            },
            {
                "delay_hours": 168,
                "message": "One week! 🎉 The hardest part is over.\n\n• Scabs should start falling off naturally (days 7-14)\n• You can gently wash with prescribed shampoo\n• Light activity is OK, avoid heavy exercise\n• The transplanted hair may look thin — this is normal\n\nMany grafts will shed in weeks 2-4 (\"shock loss\") — don't panic! New growth starts at month 3-4.",
                "panic_button": True
            },
            {
                "delay_hours": 336,
                "message": "2 weeks post-transplant! Most scabs should be gone. 👍\n\n• You can resume most normal activities\n• Wear a hat in direct sunlight for the next month\n• Hair shedding (\"shock loss\") is starting — this is expected\n• The transplanted follicles are alive underneath\n\nNew growth begins around month 3. Full results at 12-18 months. Patience is key! 🌱",
                "panic_button": True
            },
            {
                "delay_hours": 720,
                "message": "One month mark! 🏁\n\nYou're likely in the \"ugly duckling\" phase — shock loss may make it look worse before it gets better. THIS IS NORMAL.\n\n• Continue being gentle with the area\n• SPF when outdoors\n• Resume all normal activities including exercise\n\nNew hairs start sprouting around month 3. We'll check in then!\n\nHappy with your experience? A review helps others find us: {review_link}",
                "panic_button": False
            },
            {
                "delay_hours": 2160,
                "message": "3 months! 🌱 You should be seeing the first new hairs growing in. Exciting!\n\nThe hair will be thin and fine at first — it thickens over the next 6-12 months.\n\n• Results improve dramatically between months 6-12\n• Take progress photos monthly\n\nHow's it looking? We'd love to see your progress! 📸",
                "panic_button": False
            }
        ]
    }
}
