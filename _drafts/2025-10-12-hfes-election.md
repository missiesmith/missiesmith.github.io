---
title: A new chapter of service with HFES
date: '2025-10-12'
news_photo: /images/news/2025-10-12-hfes-election.jpeg
news_photo_alt: HFES Secretary-Treasurer-Elect activities at ASPIRE
news_photos:
- path: /images/news/2025-10-12-hfes-election-2.jpeg
  alt: Virginia Tech reunion happy hour at HFES
---

The Human Factors and Ergonomics Society has been part of Dr. Smith's professional life since graduate school. At the HFES ASPIRE annual meeting, she officially began serving as Secretary-Treasurer-Elect for the 2025–2027 leadership term and received the Bentzi Karsh Early-Career Service Award.

The award recognizes service and outreach to the profession, which is particularly meaningful given how much of her HFES involvement has centered on supporting students and early-career researchers.

The meeting was also a chance to catch up with friends and fellow Virginia Tech alumni at a reunion happy hour. One of the things we appreciate about professional societies is that they bring people together long after they've left the same lab or university.

[About the Bentzi Karsh award](https://www.hfes.org/Education-Career-Resources/Student-Resources-Awards/Student-Awards-and-Grants).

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
