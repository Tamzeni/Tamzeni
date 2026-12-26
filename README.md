<a href="monder.pcap">
  <picture>
    <source media="(max-width: 600px) and (prefers-color-scheme:dark)" srcset="art/packet-tall-dark.svg">
    <source media="(max-width: 600px)" srcset="art/packet-tall-light.svg">
    <source media="(prefers-color-scheme: dark)" srcset="art/packet-wide-dark.svg">
    <img src="art/packet-wide-light.svg" width="100%" alt="Monder. I build software. My background is in security. Below, a network packet shown byte by byte and decoded, except for 31 bytes at the end. Mobile: Swift, React Native. Web: TypeScript, React. Backend: Go, Python, Django. Automation: Python, PowerShell. Infrastructure: Azure, Linux, Docker. Security: Sentinel, Wazuh, Scapy. Certified: CySA+, AZ-500. Works at: Revaluar. Off the clock: Cars, Ferrari first.">
  </picture>
</a>

That is a real packet with valid checksums. [Download it](https://github.com/Tamzeni/Tamzeni/raw/main/monder.pcap) and open it in Wireshark, or run `tcpdump -A -r monder.pcap`.

**One message in it is still hidden.** The port the packet was sent to is the key. If you read it, [email me the last word](mailto:me@tamzeni.com?subject=I%20read%20the%20packet).

## What I do

- **Security operations:** I investigate alerts and respond to phishing, stolen accounts and malware, using Microsoft Sentinel, Defender and Wazuh.
- **Networks and access:** I've secured networks across 200+ locations and kept their payment systems isolated to meet PCI-DSS. I also set up Active Directory, Entra ID and multi-factor sign-in.
- **Automation:** I write Python, PowerShell and Bash scripts. Automating user accounts at one company saved 26 working days a year.
- **Mobile apps:** I've shipped a SwiftUI app to the App Store, and a React Native ordering app with Stripe payments to both the App Store and Google Play.
- **Web and backend:** I build with TypeScript, React, Go, Python and Django, from the database to the browser.
- **Infrastructure:** I run Linux servers, Docker, Cloudflare and automated deploys, plus a 14-machine home lab for testing.
- **AI:** I spent a year reviewing AI-written code for bugs and security holes, such as SQL and command injection.

## Selected work

The two biggest things here started because I was bored.

<a href="https://github.com/Tamzeni/NetCreep"><img src="art/netcreep.webp" width="100%" alt="NetCreep's dashboard with network speed, open alerts and the busiest devices, using made-up data"></a>

**[NetCreep](https://github.com/Tamzeni/NetCreep)** shows who is on your network, who they talk to and when something looks wrong.
It keeps everything in one file on your own machine and sends nothing out unless you set up notifications.
<br><sub>Python, Django, Scapy, SQLite</sub>

<br>

<a href="https://apps.apple.com/us/app/mokh-mind-games-offline/id6850004377"><img src="art/mokh.webp" width="100%" alt="Four Mokh screens: stats, home, a memory game and an attention game"></a>

**[Mokh](https://apps.apple.com/us/app/mokh-mind-games-offline/id6850004377)** is an iPhone and iPad app with 27 original brain-training games that adapt to how you play.
It's free, with no ads, no account and no network access. [Read the code](https://github.com/Tamzeni/mokh).
<br><sub>Swift, SwiftUI, SwiftData</sub>

**The story:** I was bored one night and wanted a brain game, but they all kept asking for about $20 a month. So I made my own, and now my friends and I play it. You can play it too: [get Mokh free on the App Store](https://apps.apple.com/us/app/mokh-mind-games-offline/id6850004377).

### Smaller tools

- **[arabic-webfont-subset](https://github.com/Revaluar/arabic-webfont-subset)** makes Arabic web fonts up to 20% smaller and proves that every letter still renders exactly the same.
- **[ai-ready](https://github.com/Revaluar/ai-ready)** has your AI agent score your website on 26 checks, then fix what fails, with your OK.

## How I rebuilt NetCreep

**The problem.** I built the first version in two weeks in 2024, out of boredom. It started packet capture from the web app, so the web app needed administrator rights. A single hole in a web page could have exposed the whole machine. It also took Postgres, Redis and 83 Python packages to watch one network.

**What I changed.** Capture is now its own process. It's the only part with administrator rights, and it opens no port. The web interface has no special rights, and the two share nothing but one SQLite file. The 83 packages are down to 8.

**What it cost.** There are now two processes to run, old packets are deleted automatically, and data from the prototype can't be carried over.

**The bug I'd tell you about.** Sometimes the capture process hung when it was stopped. Its stop handler took a lock, and `sudo` could deliver a second stop signal while the first one still held it, so it waited forever. The handler now only sets a flag, and a test [sends the signal twice](https://github.com/Tamzeni/NetCreep/commit/0df00cd).

## Background

**Certifications:** CompTIA CySA+, Security+, Network+ and A+, Microsoft AZ-500 and SC-900<br>
**Education:** BSc in Computer Science, University of Tripoli. Cybersecurity Diploma, Vancouver Career College, where I also helped teach 60+ students<br>
**Languages:** English, Arabic and basic Italian<br>
**Now:** [Revaluar](https://github.com/Revaluar)<br>
**Off the clock:** Cars, Ferrari above all. It's why one line of the packet lights up red

[tamzeni.com](https://tamzeni.com) · [LinkedIn](https://www.linkedin.com/in/monder-a-735626aa/) · [me@tamzeni.com](mailto:me@tamzeni.com)
