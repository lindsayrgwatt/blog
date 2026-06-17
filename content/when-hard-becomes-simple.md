Title: When Hard Becomes Simple
Date: 2026-04-19 10:00
Author: lindsayrgwatt
Category: Technology
Tags: ai
Slug: when-hard-becomes-simple
Status: published

My first job out of college was working at a management consultancy. For me, it was a great way to start my career. I love ideas and consultancies are idea factories. 

Consultants hoard mental models and frameworks and then put businesses through a mental model meat grinder. From this viscera emerges slide decks and excel spreadsheets telling businesses what to do (and this is ultimately why I left consulting; I like doing).

One of the frameworks that stuck with me (beyond 2x2 matrices) was the notion of megatrends, where an abundance of something removes an old constraint and all the chips are up in the air. Here’s a vintage BCG slide of what this looks like (side note: it’s amazing how little slides have come in 25 years):

![Very old megatrend slide]({static}/images/2026/04/megatrends_framework.png)

We all live through megatrends. Some feel extremely tangible - the rise of the smartphone has directly impacted literally everyone - whereas you can sense the impact of others but you can’t necessarily see them - the rise of China, environmental change.

Right now the megatrend of the moment is the rise of AI. For me, this actually feels like the most tangible megatrend I’ve ever experienced. It’s upended my professional life in a way no technology previously has. What I’m more interested in is the way it’s impacting my personal life.

Simply put, AI is letting me take on more challenging personal projects than I previously could have. Things that were previously “hard” and would take a “long time” can now be done in hours or even minutes. Let’s walk through a few examples and a few reflections on this.

A simple example is this blog. I use a system called [Pelican](https://getpelican.com) to publish this blog. It comes with a default style (“theme”) it applies to every post. For years I’ve wanted to change this but the themes were a daunting rats nest of CSS. I’m confident I could have figured it out but it felt like a slog to sit down and learn all this CSS for a change I’d make once and never go back to.

Enter AI. I found some examples of CSS styles that I like and asked the AI to write a new blog theme for me. Within a minute it had written one and applied it to my site. Very satisfying and humbling.

Another recent example is that earlier this week I learned about the [Aadam Jacobs Collection at the Live Music Archive](https://archive.org/details/aadamjacobs). Turns out that a guy in Chicago named Aadam Jacobs spent 40 years taping all the shows he went to. He has something like 10,000 tapes and they are now getting mastered and uploaded to the Internet Archive. About 2,500 are currently available.

This is the sort of archive I adore. I love music. I love live shows. I always want to hear sets from my favorite bands and see how their live experience differs from the album.

But I don’t want to have to scroll through a list of 2,500 links to find the music I like. Even if I took the time to go through each one I doubt I could remember all the bands I know and would undoubtedly skip over some. In a time before AI this would have joined the long list of “this is interesting, one day, if I have the time, I’ll get to it” projects.

I have Claude installed on my Mac and asked it (via CoWork) if it could see my music collection. Apple Music has a database of all the artists in my library and it turns out Claude could (eventually) read it and figure out my tastes.

I then asked it to read the link above and go through all the music. Turns out it couldn’t do that but it did helpfully tell me how to download the archive as a JSON file that it could read  off my machine. I then asked it to go through the archive and find two groups of music:

* Concerts by artists already in my library
* Concerts by artists similar to artists in my library

About a minute or two later I had a list of 79 recordings by 36 artists in my library and 176 new artists recommended. So far, the results seem good. I’ve enjoyed listening to [Cinematic Orchestra](https://archive.org/details/ajc00606_cinematic-orchestra-2003-06-28/CinematicOrchestra2003-06-28t03.flac), [Squarepusher](https://archive.org/details/ajc02951_squarepusher2012-11-03) and [Nirvana](https://archive.org/details/ajc00795_nirvana-1989-07-08).

One more example for you.

Last year was the hundredth anniversary of the New Yorker. I’m a faithful weekly reader of the print edition because I love both good writing and the print experience. The cover! The three column layout! Cartoons and poems and illustrations breaking up a long article! All of this is detail and minutiae is lost when you read online.

As part of their hundredth anniversary, every issue had a reflection on a historical article that a writer felt was significant. This was a wonderful way to discover some great writing from prior years. Rebecca West passed away in 1983; her profile of [the Crown vs. William Joyce](https://www.newyorker.com/magazine/1945/09/29/the-crown-versus-william-joyce) from 1945 is just as poignant now as it was when she wrote it (take a moment to read it; you won’t regret it).

I wanted to find a way to read these, plus a list of other New Yorker articles I’d written down over the years. I also wanted to read these in their original print format.

In theory, this is possible because the New Yorker has an interesting [archives](https://archives.newyorker.com/landing). Every page of every issue has been scanned and you can digitally flip from page to page. The entire original library is available for you as part of your subscription.

While nifty, this is also incredibly cumbersome and reading like this quickly becomes tedious. However, you can print arbitrary pages of issues as a PDF - which gave me an idea. Why not download every good article (plus the cover) and then print them all in color and get them bound?

Step one was tedious and involved finding and printing to PDF all the articles. I was left with 172 articles and the first problem appeared: there were 5,990 pages of articles. At $0.20/page this would cost over $1,000 to print.

But anyone who has looked at a historical New Yorker articles from the 60s, 70s or 80s is quickly struck by something: most of the magazine is ads. Articles start out with back-to-back pages of three column text but this is just a tease to serve you ads. If you like the story you quickly find a full page ad and then a lonely single column of text lurking between two columns of ads.  As you go deeper in the article the columns dance to the left and right to attempt to get you to look at an ad. This pattern repeats itself again and again across stories and decades until the rise of TV and the Internet destroyed the printed publishing business.

You can actually calculate a “compression ratio” for an article to determine just how much of it is ads. Imagine an “uncompressed” article as being just the original columns of text. How many pages would be needed for them vs. the number of pages in the original layout? It turns out that some articles can be compressed up to 80%! 1980’s [“Within the Context of No Context”](https://www.newyorker.com/magazine/1980/11/17/within-the-context-of-no-context) clocks in at 110 pages in the magazine but only needs 22 pages of columns.

Here’s a chart showing the compression ratio over time for the 172 articles mentioned above:

![Look at all those ads]({static}/images/2026/04/new_yorker_ad_distribution.png)

The first issues had no ads. There’s a steady rise in the portion of pages devoted to ads, consistently crossing 50% at the end of the 1940s. The 1950s to mid-1980s are a golden age of magazine publishing with 3 out of 4 or pages being ads. Then begins a swift decline back to almost zero and no recent reader can imagine a world of fat magazines with articles hidden inside the ads.

(This chart is also a great example of compression. There’s 100 years of growth, stagnation, decline and rebirth captured in this semicircle. It is a meaningful, but crude, reduction of the epic narratives of this time.)

It turns out that you can reduce the 5,990 pages down to 2,344 if you just strip out the ads. Printing and binding five approximately five hundred page volumes is actually reasonable.

Now, I lack the patience to manually go and remove the ads from 5,990 pages of New Yorker articles. But I do know a little bit about computers and machine learning and it seemed to me like it should be straigthforward for a computer to identify if a column in a New Yorker article is an ad or text. This is a consequence of the unflinching regularity of the New Yorker’s style: they’ve had a three column layout for almost 80 years and, except for a brief period in the 1980s, the ads are always a full column height.

Unfortunately I do not know how to code this myself. I know all the components (I’ll need to a training data set of articles with columns labeled as “ads” vs. “text”, I’ll use that to train a model, another program can copy/paste those columns from the original PDF to a new PDF that is only the “text” columns) but this is more than my coding abilities.

Enter AI again. I’m pretty good at breaking down problems into little descriptions and I threw it at the AI. Within a few days I had a computer vision pipeline that would have been state of the art back in 2018 when I was at Amazon (I know; we built one for training a robot); now it’s a commodity you can spin up at home.

After a bit of tinkering and burning a lot of tokens, I’m now the proud owner of five volumes of bound New Yorker articles (it still cost about $300 to get printed; I had to settle on black and white and they were too big to get spiral bound), each represents a set of decades:

![Bound New Yorkers]({static}/images/2026/04/bound_new_yorkers.jpg)

Here’s how it appears when you collapse the columns:

![Sample New Yorker]({static}/images/2026/04/new_yorker_example.jpg)

On the right side you can see two columns from one page; a bit of the ads hasn’t been fully cropped out. The third column comes from another page and then the last page is just the remaining two columns of the article; the third column with an ad has been removed. It’s not perfect but it’s a reasonably faithful representation of the original article and, most importantly, an enjoyable reading experience that maintains the quirkiness of a print New Yorker.

Okay. We’re over a thousand words into this article and what is the point? Well, I’m loving that AI is helping me take try harder things in my personal life. If I can find a way to make something “software-shaped” then it feels like there is no limit (other than the cost of tokens) to do what I want. This is an intoxicating sensation.

In 2011 the venture capitalist Marc Andreessen said “software is  eating the world” and is certainly feels like it is hungrier than ever in 2026. My default pattern is to try and make my problems look like software. If I want to build something, can in be 3D printed or CNCed? If I want a drawing, can it be done by a [NextDraw](https://bantamtools.com/products/bantam-tools-nextdraw-8511) or kin? Software is the hammer and every project is the nail.

This also means that I’m spending less time learning “how” to do things and instead focus on thinking about what do I *really* want and how can I crisply describe this. I have no idea how the image classifier underlying my New Yorker is coded; I know very clearly exactly what inputs and outputs are needed - and that’s enough. This feels a bit unsettling; I don’t know how the software works but I know how to bring it together. This is no different that not knowing how my car works but being able to drive it, but since I used to have to write the underlying code it feels weird.

The last thought that goes through my mind is that this is both improving my life and does not show up in any sort of statistic. Nothing I’m doing here increases GDP. My personal productivity is up but since I’m not selling anything here there’s no official measure of it. More importantly for me, just being able to do this makes me happier. I don’t know that we need to be able to measure this but it sure would be nice if we could attribute these gains back to society rather than just talking about AI-induced job losses and economic displacement.