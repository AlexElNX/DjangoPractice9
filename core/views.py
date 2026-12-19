from django.shortcuts import render


def about_bio(request):
    context = {
        "section": "About Me",
        "subsection": "Biography",
        "items": [
            "Computer Science and software engineering student focusing on C++, C#, and web apps.",
            "Building full-stack projects and practicing algorithmic problem solving.",
            "Balancing academic coursework with hands-on deployments and UI polish.",
        ],
    }
    return render(request, "section.html", context)


def about_facts(request):
    context = {
        "section": "About Me",
        "subsection": "Fun Facts",
        "items": [
            "Rhythm guitar fan who drills thrash metal riffs between coding sprints.",
            "Enjoys open-world RPGs and action games on weekends.",
            "Prefers dark themes everywhere to save eyes during late-night builds.",
        ],
    }
    return render(request, "section.html", context)


def city_overview(request):
    context = {
        "section": "New York City",
        "subsection": "Overview",
        "items": [
            "Five-borough metropolis at the mouth of the Hudson River with four distinct seasons.",
            "Global hub for finance, media, tech, and culture with dense transit.",
            "High-energy mix of historic brownstone blocks, skyscrapers, and neighborhood hubs.",
        ],
    }
    return render(request, "section.html", context)


def city_landmarks(request):
    context = {
        "section": "New York City",
        "subsection": "Landmarks",
        "items": [
            "Central Park and the High Line for walks and skyline views.",
            "Brooklyn Bridge and the Staten Island Ferry overlooking Lower Manhattan.",
            "The Met, Broadway theaters, and classic neighborhood diners.",
        ],
    }
    return render(request, "section.html", context)
