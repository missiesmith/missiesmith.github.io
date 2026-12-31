---
categories: news
title: Starting off Spring 2026 together
date: '2026-01-16'
news_photo: /images/news/2026-01-16-first-lab-meeting-2026.jpg
news_photo_alt: Our first lab meeting of Spring 2026
---

A new semester means new projects, new questions to figure out, and a chance to get everyone back together. We kicked off Spring 2026 with our first lab meeting on January 16.

We're looking forward to another semester of learning from one another and seeing where our projects take us.

{% assign news_photo_file = site.static_files | where: "path", page.news_photo | first %}
{% if news_photo_file %}

![{{ page.news_photo_alt }}]({{ page.news_photo | relative_url }})

{% endif %}
