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

<section class="home-section home-split">

  <div class="home-intro">
    <h1>About Dr. Smith</h1>

    <p class="home-subtitle">
      Assistant Professor of Industrial & Systems
      Engineering | Auburn University
    </p>

    <p>
      My research broadly focuses on understanding how people interact with emerging technologies and how we can use that understanding to engineer better systems. I also direct the Cognitive Engineering and Computing (CEC) Lab, which brings together students and researchers interested in human factors and emerging technologies. My approach to research has been shaped by my experiences in both academia and industry. Before joining Auburn in 2024, I spent four years as a Research Scientist at Meta Reality Labs and two years as an Assistant Professor at Oakland University.
    </p>

    <p>
      Throughout my career, I have had opportunities to contribute to the field in ways that extend well beyond research. I care deeply about mentorship, education, and professional development. I have mentored more than 160 students and early-career researchers across academia and industry, and helping people navigate their own educational and professional paths is one of my favorite parts of my job. I also serve as Director of Auburn's Occupational Injury Prevention Program, where I help prepare the next generation of occupational safety and human factors professionals.
    </p>

    <p>
      I am actively involved in the human factors and extended reality communities, currently serving as Secretary-Treasurer of the Human Factors and Ergonomics Society (HFES) and having held several leadership roles within HFES, IEEE VR, and IEEE ISMAR.
    </p>

    <p>
      <a href="{{ '/portfolio/' | relative_url }}">Research</a>
      &nbsp; | &nbsp;
      <a href="{{ '/publications/' | relative_url }}">Publications</a>
      &nbsp; | &nbsp;
      <a href="{{ '/files/MSmith_CV_Public.pdf' | relative_url }}">CV</a>

      {% if site.author.email %}
        {% assign email_parts = site.author.email | split: "@" %}
        &nbsp; | &nbsp;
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
      </p>
    </div>

  <div class="home-portrait">
    <img
      src="{{ '/images/headshot.jpg' | relative_url }}"
      alt="Missie Smith">
  </div>

</section>


<!-- RESEARCH AREAS -->

<section class="home-section">

  <h2>Research</h2>

  <div class="home-grid">

    <div>
      <h3>Augmented & Extended Reality</h3>
      <p>
        Integration of digital and physical information
        in immersive and augmented environments.
      </p>
    </div>

    <div>
      <h3>Cognitive Engineering</h3>
      <p>
        Human information processing, attention,
        and adaptive information presentation.
      </p>
    </div>

    <div>
      <h3>Human–Systems Integration</h3>
      <p>
        Human interaction with intelligent technologies
        in complex operational environments.
      </p>
    </div>

  </div>

  <p>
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

  <p>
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

  <div class="home-grid">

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