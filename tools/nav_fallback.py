"""Plain-HTML fallback for the header and footer that site/assets/js/main.js draws in the browser.

Browsers that run JavaScript replace the placeholder <div> with the full header and footer, as before.
Crawlers and AI bots that read the raw HTML only see the <noscript> block, which links to the same
pages. Keep the phone numbers and room list in step with site/assets/js/config.js and data.js.
"""

HEADER = (
    '<div id="site-header"><noscript><nav aria-label="Main links"><ul>\n'
    '<li><a href="index.html">Home</a></li>\n'
    '<li><a href="collections.html">Collections</a></li>\n'
    '<li><a href="collections.html#living">Living room</a></li>\n'
    '<li><a href="collections.html#bedroom">Bedroom</a></li>\n'
    '<li><a href="collections.html#kitchen">Modular kitchen</a></li>\n'
    '<li><a href="collections.html#dining">Dining</a></li>\n'
    '<li><a href="collections.html#office">Home office</a></li>\n'
    '<li><a href="collections.html#storage">Storage</a></li>\n'
    '<li><a href="elite-card.html">Elite Card</a></li>\n'
    '<li><a href="stores.html">Showrooms</a></li>\n'
    '<li><a href="about.html">About us</a></li>\n'
    '<li><a href="contact.html">Contact</a></li>\n'
    '</ul><p>Call <a href="tel:+919917233664">+91 99172 33664</a></p></nav></noscript></div>'
)

FOOTER = (
    '<div id="site-footer"><noscript><footer><nav aria-label="Footer links">\n'
    '<h2>Shop</h2><ul>\n'
    '<li><a href="collections.html#living">Living room</a></li>\n'
    '<li><a href="collections.html#bedroom">Bedroom</a></li>\n'
    '<li><a href="collections.html#kitchen">Modular kitchen</a></li>\n'
    '<li><a href="collections.html#dining">Dining</a></li>\n'
    '<li><a href="collections.html#office">Home office</a></li>\n'
    '<li><a href="collections.html#storage">Storage</a></li>\n'
    '</ul>\n'
    '<h2>Popular in Dehradun</h2><ul>\n'
    '<li><a href="sofas-in-dehradun.html">Sofas</a></li>\n'
    '<li><a href="recliners-in-dehradun.html">Recliners</a></li>\n'
    '<li><a href="sofa-cum-bed-in-dehradun.html">Sofa cum beds</a></li>\n'
    '<li><a href="centre-table-in-dehradun.html">Centre tables</a></li>\n'
    '<li><a href="tv-unit-in-dehradun.html">TV units</a></li>\n'
    '<li><a href="beds-in-dehradun.html">Beds</a></li>\n'
    '<li><a href="mattress-in-dehradun.html">Mattresses</a></li>\n'
    '<li><a href="dressing-table-in-dehradun.html">Dressing tables</a></li>\n'
    '<li><a href="godrej-almirah-in-dehradun.html">Godrej almirahs and wardrobes</a></li>\n'
    '<li><a href="home-lockers-in-dehradun.html">Home lockers</a></li>\n'
    '<li><a href="dining-tables-in-dehradun.html">Dining tables</a></li>\n'
    '<li><a href="office-chairs-in-dehradun.html">Office chairs</a></li>\n'
    '<li><a href="study-table-in-dehradun.html">Study tables</a></li>\n'
    '<li><a href="modular-kitchen-in-dehradun.html">Modular kitchens</a></li>\n'
    '<li><a href="wedding-furniture-dehradun.html">Wedding furniture</a></li>\n'
    '</ul>\n'
    '<h2>Help</h2><ul>\n'
    '<li><a href="shortlist.html">My shortlist</a></li>\n'
    '<li><a href="elite-card.html">Elite Card Programme</a></li>\n'
    '<li><a href="about.html">About us</a></li>\n'
    '<li><a href="contact.html">Get a quote</a></li>\n'
    '</ul>\n'
    '<p>Call <a href="tel:+919917233664">+91 99172 33664</a>. After-sales: '
    '<a href="tel:+919012106106">+91 90121 06106</a>.</p>\n'
    '<p>Home Decor Enterprises, No 23, Saharanpur Road, Patel Nagar, Dehradun 248001</p>\n'
    '</nav></footer></noscript></div>'
)
