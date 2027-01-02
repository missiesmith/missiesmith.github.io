---
title: What can psychology teach us about engineering AR?
date: 2024-10-30
news_photo: /images/news/2024-10-30-csulb-talk.jpeg
news_photo_alt: Dr. Smith visiting California State University, Long Beach
news_photo_position: "100% 10%"
---

Designing an augmented reality display for a driver is as much a question about human attention and perception as it is about technology. So it was a natural fit for Dr. Smith to visit the psychology department at California State University, Long Beach, and discuss how the two disciplines intersect.

Her seminar, *Designing Novel Technology: A Case Study in Augmented Reality for Drivers*, explored how our understanding of human information processing can guide decisions about what AR interfaces should look like and where information should appear.

An especially nice part of the visit was reconnecting with good friend and fellow human factors researcher Dr. Gabriella Hancock, who hosted the visit.

{% assign news_photo_file = site.static_files | where: "path", page.news_photo | first %}
{% if news_photo_file %}

![{{ page.news_photo_alt }}]({{ page.news_photo | relative_url }})

{% endif %}
