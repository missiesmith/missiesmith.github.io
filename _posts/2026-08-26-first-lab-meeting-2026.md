---
categories: news
title: New semester, familiar faces, and new ones
date: '2026-08-26'
news_photo: /images/news/2026-08-26-first-lab-meeting-2026.jpeg
news_photo_alt: First CEC Lab meeting of Fall 2026
---

We're back for Fall 2026! At our first lab meeting of the semester, we got to catch up with returning lab members and welcome some new faces.

We're looking forward to seeing what everyone brings to the lab this semester, both in their own projects and in the ways we learn from one another.

{% assign news_photo_file = site.static_files | where: "path", page.news_photo | first %}
{% if news_photo_file %}

![{{ page.news_photo_alt }}]({{ page.news_photo | relative_url }})

{% endif %}
