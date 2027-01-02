---
title: Returning to Virginia Tech for CHCI’s 30th anniversary
date: 2025-09-26
news_photo: /images/news/2025-09-26-vt-chci-rising-star.jpeg
news_photo_alt: Dr. Smith receiving the Virginia Tech CHCI Rising Star Award
news_photo_position: "0% 20%"
news_photos:
- path: /images/news/2025-09-26-vt-chci-rising-star-2.jpeg
  alt: Reconnecting with the Virginia Tech CHCI community
---

There's something special about returning to the place where so many of your research interests took shape. Dr. Smith headed back to Virginia Tech for the 30th anniversary of its Center for Human-Computer Interaction (CHCI), where she received a Rising Star Award. Receiving the award from her own PhD advisor and emcee of the event, Dr. Joe Gabbard, made it especially meaningful.

The visit was also an opportunity to reconnect with the HCI community that was such an important part of her PhD experience, like office- and lab-mate Ali Haskins. Congratulations to CHCI on three decades of bringing people from different disciplines together to study how we interact with technology.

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
