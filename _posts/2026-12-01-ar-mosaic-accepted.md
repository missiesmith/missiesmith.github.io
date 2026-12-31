---
permalink: /news/ar-mosaic-accepted/
title: AR-MOSAIC Is Heading to IEEE VR 2027
date: 2026-12-01
categories: news
news_photo: /ar-mosaic/images/ar-mosaic-full.png
news_photo_alt: AR-MOSAIC workshop logo
---

Two researchers can study the same augmented reality interface and come away with entirely different conclusions. Are they asking different questions, making different assumptions, or even using the same words to mean different things?

As part of our NSF CAREER project activities, we're bringing together researchers from across the XR community to tackle these questions at IEEE VR 2027 in Melbourne, Australia. Our newly accepted workshop, **AR-MOSAIC (Models of Systems, Assumptions, Interfaces, and Context)**, is designed to get participants actively working together by mapping their perspectives, challenging existing frameworks through concrete design scenarios, and identifying opportunities for research that bridges disciplinary boundaries.

We're organizing AR-MOSAIC in collaboration with Yu (Brooke) Zhao (Kennesaw State University), Amelia Warden (University of Michigan), Rick Skarbez (La Trobe University), and Arpit Bhatia (University of Copenhagen).

Learn more on the [AR-MOSAIC workshop website](https://missiesmith.github.io/ar-mosaic/).

[IEEE VR 2027 workshop program](https://ieeevr.org/2027/program/workshop/)

{% assign news_photo_file = site.static_files | where: "path", page.news_photo | first %}
{% if news_photo_file %}

![{{ page.news_photo_alt }}]({{ page.news_photo | relative_url }})

{% endif %}
