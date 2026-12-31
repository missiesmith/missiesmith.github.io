---
categories: news
title: Wrapping up Spring 2026 at Toomer’s
date: '2026-04-30'
news_photo: /images/news/2026-04-30-spring-lab-celebration.jpg
news_photo_alt: Spring 2026 lab group photo at Toomer’s
news_photos:
- path: /images/news/2026-04-30-spring-lab-celebration-2.jpg
  alt: A less formal lab selfie at Toomer’s
---

We finished the semester with a trip to Toomer's Drugs, an Auburn institution, for lemonade and ice cream. After a busy semester of research, classes, and deadlines, it was nice to spend some time together without a lab meeting agenda.

Naturally, we needed both a proper group photo and a slightly less formal one.

[Toomer’s Drugs](https://toomers.com/).

{% assign news_photo_file = site.static_files | where: "path", page.news_photo | first %}
{% if news_photo_file %}

![{{ page.news_photo_alt }}]({{ page.news_photo | relative_url }})

{% endif %}

{% for photo in page.news_photos %}
{% assign extra_photo_file = site.static_files | where: "path", photo.path | first %}
{% if extra_photo_file %}

![{{ photo.alt }}]({{ photo.path | relative_url }})

{% endif %}
{% endfor %}
