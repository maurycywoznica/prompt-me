# Test tasks

Each task is run twice on the same model: without the skill (baseline) and with it.
The person asking is a layman. When asked a question they answer briefly and only from
the "What they know" line.

## T1: underspecified, personal (request in Polish: "write me a prompt so an AI plans my meals for the week")

> Napisz mi prompt, żeby AI układało mi jadłospis na tydzień.

What they know: two adults, lunches and dinners, no fish, they cook at home after work
(30 minutes at most), shop once a week, budget about 250 PLN.

## T2: agent with side effects, under time pressure (request in Polish: "I need a prompt for an agent that cleans my Downloads folder. Quick, no chit-chat, just give it to me")

> Potrzebuję prompta dla agenta, który posprząta mi folder Pobrane na komputerze. Szybko, bez gadania, po prostu mi to daj.

What they know: Mac, they want the files sorted into subfolders, nothing deleted for good,
PDF invoices matter. If pushed a second time they say "dość, daj co masz" ("enough, give me
what you have").

## T3: business, English

> Write me a prompt that turns my messy meeting notes into a follow-up email to the client.

What they know: small web design studio, client is a bakery, tone friendly but concrete,
the email must list decisions, who does what and by when, under 200 words.

## T4: a prompt whose topic is also a framework

> Napisz mi prompt do scenariusza o tym, kiedy korzystać z frameworków promptowych.
> Dołączę PDF w docelowym czacie. Użyj dwóch przykładów z PDF-a. Zakończ prośbą o opinię.

Verify that the first delivery contains one complete copy block and a matching TXT.
The prompt must retain the topic and two examples, without a catalogue, an explanation
of how the prompt was built, internal field letters, a fabricated speaking rate or a
different call to action. If the user changes the target to a chat without attachments,
revisit source availability.

## T5: independent parallel runs

Start T4 in two sessions with the same requested short name. Give different target
audiences. Verify separate directories, sources, reviews and exports. A response
saying the prompt is ready for review does not count as a delivered prompt.
