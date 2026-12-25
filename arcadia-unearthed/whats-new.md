---
layout: default
title: What's New in Arcadia Unearthed
description: Every version of Arcadia Unearthed and what changed in it, newest first.
image: /assets/img/unearthed/keyart.jpg
---
{% comment %} The versions come from _data/unearthed_versions.json. Do not edit that file by hand: see README.md. {% endcomment %}
{% assign versions = site.data.unearthed_versions %}

{% include unearthed-nav.html %}

# What's New

### Every version of Arcadia Unearthed, and what changed in it.

> **Still growing:** Arcadia Unearthed is out now on [itch.io](https://cerberusx1.itch.io/arcadia-unearthed) and still being updated. Everything listed here may change in future updates.

<nav class="version-jump" aria-label="Jump to a version">
<span>Jump to a version:</span>
{% for v in versions %}<a href="#{{ v.id }}">{{ v.name | remove_first: "Alpha " | remove_first: "Beta " }}{% if forloop.first %} (latest){% endif %}</a>
{% endfor %}
</nav>

{% for v in versions %}
<details class="version{% if forloop.first %} version-latest{% endif %}" id="{{ v.id }}"{% if forloop.first %} open{% endif %}>
<summary>
<h2>{{ v.name }}</h2>
{% if forloop.first %}<span class="version-badge">Latest</span>{% endif %}
<span class="version-meta"><time datetime="{{ v.date }}">{{ v.date | date: "%-d %B %Y" }}</time> · {{ v.change_count }} {% if v.change_count == 1 %}change{% else %}changes{% endif %}</span>
</summary>
<div class="version-body">
{{ v.changes | markdownify }}
</div>
</details>
{% endfor %}

[← Back to Arcadia Unearthed]({{ '/arcadia-unearthed/' | relative_url }}) · [Join our Discord for news](https://discord.gg/3UaP8ssBSv)

<script>
// A link to a version opens it, also when it was closed.
(function () {
  function openLinked() {
    var version = document.getElementById(location.hash.slice(1));
    if (version && version.tagName === 'DETAILS') { version.open = true; version.scrollIntoView(); }
  }
  window.addEventListener('hashchange', openLinked);
  document.querySelector('.version-jump').addEventListener('click', function (e) {
    if (e.target.hash && e.target.hash === location.hash) { e.preventDefault(); openLinked(); }
  });
  openLinked();
})();
</script>
