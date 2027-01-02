---
layout: home
permalink: /
title: "Missie Smith, PhD"
author_profile: false
redirect_from: 
  - /about/
  - /about.html
---

<!-- INTRODUCTION -->

<section class="home-section home-split home-about">

  <div class="home-intro">
    <h1>About Dr. Smith</h1>

    <p class="home-subtitle">
      Assistant Professor of Industrial & Systems
      Engineering
    </p>

    <nav class="home-quick-links" aria-label="Professional links">
      <a href="{{ '/portfolio/' | relative_url }}">Research</a>
      <a href="{{ '/publications/' | relative_url }}">Publications</a>
      <a href="{{ '/files/MSmith_CV_Public.pdf' | relative_url }}">CV</a>

      {% if site.author.email %}
        {% assign email_parts = site.author.email | split: "@" %}
        <a href="#contact"
          id="contact"
          data-user="{{ email_parts[0] | escape }}"
          data-domain="{{ email_parts[1] | escape }}"
          onclick="this.href='mailto:' + this.dataset.user + '@' + this.dataset.domain;">
          Email
        </a>
        <noscript>
          {{ email_parts[0] }} [at] {{ email_parts[1] }}
        </noscript>
      {% endif %}
    </nav>

    <p>
      I spend a lot of time thinking about how people interact with technology. What makes some technologies intuitive and others frustrating? How does the context in which we use technology change what we need from it? And how can we use what we know about people to design better systems? These questions drive much of our work in the Cognitive Engineering and Context (CEC) Lab, which I direct at Auburn. One example is my NSF CAREER project, through which we are developing a human-centered theoretical framework for the design of augmented reality interfaces while creating educational opportunities that make emerging technologies and research more accessible.
    </p>

   
  </div>

  <div class="home-portrait">
    <img
      src="{{ '/images/headshot.jpg' | relative_url }}"
      alt="Missie Smith">
  </div>

  <div class="home-bio">
     <p>
      The way I approach these questions has been shaped by my experiences in both academia and industry. Before joining Auburn in 2024, I spent four years as a Research Scientist at Meta Reality Labs and two years as an Assistant Professor at Oakland University. Working in both settings has given me an appreciation for the connections between foundational research, real-world design challenges, and the people who work to bridge the two.
    </p>

    <p>
      Just as much as I enjoy the research itself, I enjoy helping others find their own place in the field. I care deeply about mentorship, education, and professional development and have mentored more than 160 students and early-career researchers across academia and industry. Helping people navigate their own educational and professional paths is one of my favorite parts of my job. This interest also extends to my role as Director of Auburn's Occupational Injury Prevention Program.
    </p>

    <p>
      My commitment to supporting others extends beyond my own lab and university. I am actively involved in the broader human factors and extended reality communities, currently serving as Secretary-Treasurer of the Human Factors and Ergonomics Society (HFES) and having held several leadership roles within HFES, IEEE VR, and IEEE ISMAR.
    </p>
  </div>

</section>


<!-- RESEARCH AREAS -->

<section class="home-section">

  <h2>Research</h2>

  <div class="home-grid">

    <div>
      <h3>Human Information Processing</h3>
      <p>
        How emerging technologies change the way people perceive, interpret, integrate, and act on information.
      </p>
    </div>

    <div>
      <h3>Human-Centered Interface Engineering</h3>
      <p>
        How human capabilities inform the design, evaluation, and engineering requirements of emerging interfaces.
      </p>
    </div>

    <div>
      <h3>Human–Systems Integration</h3>
      <p>
        How information, attention, decision-making, and control are distributed between people and increasingly intelligent technologies.
      </p>
    </div>

  </div>

  <p class="home-section-link">
    <a href="{{ '/portfolio/' | relative_url }}">
      Explore my research &rarr;
    </a>
  </p>

</section>


<!-- FEATURED RESEARCH

<section class="home-section">

  <h2>Featured Research</h2>

  {% assign featured_projects = site.research | where: "featured", true | sort: "order" %}

  {% for project in featured_projects %}
    {% include research-summary.html project=project %}
  {% endfor %}

</section> -->

<!-- NEWS -->

<section class="home-section">

  <h2>Recent News</h2>

  {% include home-news.html %}

  <p class="home-section-link">
    <a href="{{ '/news/' | relative_url }}">
      All news &rarr;
    </a>
  </p>

</section>

<!-- PUBLICATIONS -->

{% comment %}
  {% include home-publications.html %}
{% endcomment %}



<!-- GET INVOLVED -->

<section class="home-section">

  <h2>Get Involved</h2>

  <div class="home-grid home-grid-two">

    <div>
      <h3>Join the Lab</h3>
      <p>
        Opportunities for graduate and undergraduate
        researchers.
      </p>
      <a href="{{ '/get-involved/#join-the-lab' | relative_url }}">
        Learn more &rarr;
      </a>
    </div>

    <div>
      <h3>Participate in Research</h3>
      <p>
        Current opportunities to participate
        in research studies.
      </p>
      <a href="{{ '/participate/' | relative_url }}">
        View opportunities &rarr;
      </a>
    </div>

  </div>

</section>