---
title: Catching up with colleagues at Georgia Tech
date: 2025-04-02
news_photo: /images/news/2025-04-02-georgia-tech-talk.jpg
news_photo_alt: Visit to Georgia Tech
---

Dr. Smith visited Georgia Tech's Industrial and Systems Engineering department to share our perspective on designing augmented reality interfaces for drivers. Thanks to Shakiba Davari for hosting the visit and making time to explore the department's research.

One especially fun part of the day was reconnecting with Yasaman Gholami, a Georgia Tech doctoral student whom Dr. Smith mentored at IEEE VR 2024 in Orlando. It's always nice when a conference connection turns into an opportunity to catch up in person.

[Learn more about Yasaman’s research](https://simtigrate.gatech.edu/people/yasaman-gholami).

{% assign news_photo_file = site.static_files | where: "path", page.news_photo | first %}
{% if news_photo_file %}

![{{ page.news_photo_alt }}]({{ page.news_photo | relative_url }})

{% endif %}
