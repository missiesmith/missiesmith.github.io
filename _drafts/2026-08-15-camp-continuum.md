---
categories: news
title: Building an XR research community at Camp Continuum
date: '2026-08-15'
news_photo: /images/news/2026-08-15-camp-continuum.jpg
news_photo_alt: Camp Continuum participants in Park City, Utah
---

What happens when you bring a group of early-career XR researchers together for a few days without a traditional conference agenda?

Dr. Smith participated in Camp Continuum in Park City, Utah, a retreat organized by Cassidy R. Nelson, Niall L. Williams, and Matt Gottsacker. The informal, participant-driven unconference format made room for genuine conversations about research, building labs, and navigating academic careers. It also led to new collaborations with Amelia Warden and Brooke Zhao.

Thanks to the organizers for creating a space to connect with other early-career researchers. We're already looking forward to the next one.

[Camp Continuum](https://camp-continuum.github.io/).

{% assign news_photo_file = site.static_files | where: "path", page.news_photo | first %}
{% if news_photo_file %}

![{{ page.news_photo_alt }}]({{ page.news_photo | relative_url }})

{% endif %}
