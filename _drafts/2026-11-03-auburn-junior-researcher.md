---
title: Outstanding Junior Faculty Researcher recognition
date: 2026-11-03
news_photo: /images/news/2026-11-03-auburn-junior-researcher.jpg
news_photo_alt: Outstanding Junior Faculty Researcher Award
---

Auburn ISE selected Dr. Smith for its Outstanding Junior Faculty Researcher award. Since the lab's launch in 2024, we've been building a research program that brings together basic questions about human information processing and practical questions about emerging technology.

It's nice to have that work recognized so early in the lab's development.

{% assign news_photo_file = site.static_files | where: "path", page.news_photo | first %}
{% if news_photo_file %}

![{{ page.news_photo_alt }}]({{ page.news_photo | relative_url }})

{% endif %}
