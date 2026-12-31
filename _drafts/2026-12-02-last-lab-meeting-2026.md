---
title: Wrapping up the fall semester
date: 2026-12-02
categories: news
news_photo: /images/news/2026-12-02-last-lab-meeting-2026.jpeg
news_photo_alt: CEC Lab end-of-semester hot chocolate and cider gathering
---

For our last lab meeting of the semester, we took a break from research to enjoy a hot chocolate bar, warm apple cider, and some time together. It was a nice way to wrap up a busy fall semester before heading into winter break.

{% assign news_photo_file = site.static_files | where: "path", page.news_photo | first %}
{% if news_photo_file %}

![{{ page.news_photo_alt }}]({{ page.news_photo | relative_url }})

{% endif %}
