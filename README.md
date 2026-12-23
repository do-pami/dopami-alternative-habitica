# Habitica for household chores, and DopaHome as an alternative

Habitica turns your life into an RPG. It can run your chores too, if you are willing to build the system first. This repository gives you a ready-made start, then an honest comparison with DopaHome, the chore app we are building.

- [chores.csv](chores.csv): 18 small chores with a room, an energy level and a rhythm
- [add_chores.py](add_chores.py): adds them to your Habitica account as repeating Dailies
- Full comparison: [DopaHome vs Habitica](https://www.do-pami.com/dopami-vs-habitica)

## Add chores to Habitica

Preview first. Nothing is sent without `--send`.

```sh
python add_chores.py                              # low-energy chores only
python add_chores.py --rooms kitchen --energy low medium
```

To create them, set `HABITICA_USER_ID` and `HABITICA_API_TOKEN` as environment variables, using the values from your Habitica settings, then add `--send`. The token works like a password: it is sent to habitica.com only and never saved. Python 3.9 or later, no dependencies.

### Tips if you have ADHD

- **Start with three to five Dailies.** `--rooms kitchen bathroom` gives you four. Missed Dailies cost health points, and a long list turns a bad week into a punishment.
- **Use "Pause Damage"** in the settings when you need a break.
- **Edit the rhythm.** The numbers in `chores.csv` are starting points, not standards of cleanliness.

## Habitica or DopaHome?

| | Habitica | DopaHome |
| --- | --- | --- |
| Built for | Habits, Dailies and To Do's in general | Household chores, room by room |
| Setup | You write the tasks, or import them as above | Starts from your rooms |
| Choosing what to do | You pick from your lists | Suggests one mission for your energy, time and room |
| Rewards | RPG: avatar, gear, quests | XP, levels and trophies for home progress |
| Availability | Available now | **Closed beta**, no public download |

**Choose Habitica** if you like RPG mechanics, want one place for all your habits, or need something today.

**Consider DopaHome** if the problem is mostly the home, shared with family, a partner or roommates, and deciding what to clean next is where you get stuck.

## Status of DopaHome

DopaHome is in closed beta and is not on the App Store or Google Play. Testers are picked from a short application on [our free Discord](https://www.do-pami.com/community/). In the meantime, the [room chore generator](https://www.do-pami.com/room-chore-generator) works in your browser without an account.

## About

Written by the [Dopami](https://www.do-pami.com/) team. We make DopaHome, so we are not neutral. This project is not affiliated with Habitica. If something here is out of date or unfair to Habitica, open an issue.

See also: [Todoist for household chores](https://github.com/do-pami/dopami-alternative-todoist) and [ADHD cleaning checklists](https://github.com/do-pami/adhd-cleaning-checklists).
