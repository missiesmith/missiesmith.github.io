---
title: Vincent Lin and Ben Tankersley share their research at Auburn
date: 2026-03-26
news_photo: /images/news/2026-03-26-auburn-research-symposium.jpg
news_photo_alt: Ben Tankersley with his Auburn Research Symposium poster
news_photos:
- path: /images/news/2026-03-26-auburn-research-symposium-2.jpg
  alt: Vincent Lin with his Auburn Research Symposium poster
---

Two of our undergraduate researchers shared posters at Auburn's spring research symposium this year.

Vincent Lin examined how in-vehicle communication affects driver behavior and performance in a simulated environment. Ben Tankersley presented his work systematically describing the steps involved in using vehicle interfaces.

The projects complement one another: one examines what happens when drivers interact with a system, while the other helps us understand what the system asks them to do in the first place. We're glad to see both students sharing the distinct pieces of our transportation research they've been developing.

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
