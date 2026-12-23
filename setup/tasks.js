/* Kids' setup lists (Dec 23, 2026). PUBLIC file: first names and app steps only. Never put PINs, birthdays, schools or private details here.
   Each task: id (never change once used), day 'today' | 'tomorrow', title, mom (true = do it with Mom), why, steps, link [label, url], video, pay (true = also on the extra-money board). */
(function () {
  var AOS = '../caleb56/', FND = 'https://script.google.com/macros/s/AKfycbzxnz8F3MI0EKpsSnJgETgk7LTYzI3B2CA6dB-wqYC7FXXI2Oa52kvAxVModttpuN9l/exec';
  var hub = { id: 'hub', day: 'today', title: 'Get into the Family Hub', video: 'hub',
    why: 'All of our apps are inside this one.',
    steps: ['Open the Family Hub.', 'Type your first name, pick your birthday, and tap <b>Come on in</b>.',
      'Put it on your home screen. iPhone (Safari): tap <b>Share</b>, then <b>Add to Home Screen</b>. Android (Chrome): tap <b>⋮</b>, then <b>Install app</b>.',
      'Tap each chore when it\'s done. If you\'re sick or hurt, use <b>Something wrong?</b> and tap <b>Tell Mom</b>.'],
    link: ['Open Family Hub', '../'] };
  var school = { id: 'school', day: 'today', title: 'Sign in to School & Chores', video: 'school',
    why: 'Your homework, missing work and chores are here. You also earn extra money here.',
    steps: ['In the Family Hub, tap <b>School & Chores</b>.', 'Type your own PIN. Mom has it if you forgot.',
      'Look at your homework and missing work. Grades may be old until the computer is connected again.',
      'If homework is missing, tap <b>＋ Add homework</b>, type it in, pick the due date and save.', 'Check off your chores.'],
    link: ['Open School & Chores', '../school/'] };

  window.SETUP = {
    due: '2026-12-24',
    kids: {
      Caleb: { color: '#0b3d2e', intro: 'Your list is your own apps: Athlete OS, recruiting and your foundation. It\'s all sit-down work, so take breaks.', tasks: [
        hub, school,
        { id: 'aos', day: 'today', title: 'Set up your #56 app', why: 'Coaches and family see what\'s in here, so your numbers need to be right.',
          steps: ['Open your #56 app and put it on your home screen the same way.', 'Tap <b>Admin login (PIN)</b>. Mom has the PIN.',
            'Open <b>Athlete Specs</b>. Fix your height and weight. Fill in wingspan, arm length and GPA if you know them.',
            'Open <b>Goals and Plans</b>. Add 3 goals: one for this season, two long-term.',
            'Open <b>Public Profile and Updates</b>. Set your home target school (your #1 pick).',
            'Open <b>Media Gallery</b>. Add your best photos and one clip.'], link: ['Open my #56 app', AOS] },
        { id: 'inbox', day: 'today', title: 'Turn on your Recruit Inbox', mom: true, video: 'recruit',
          why: 'Coach emails, camp invites and messages go to one place. The app files them for you, and Mom can see them too.',
          steps: ['In your #56 app, log in as admin and open <b>Recruit Inbox</b>.', 'Tap <b>Check email now</b>. If it says it needs permission, get Mom. She clicks Allow.',
            'Tap <b>Automatic check</b> so it says ON. It checks every 6 hours.'], link: ['Open my #56 app', AOS] },
        { id: 'forward', day: 'today', title: 'Put your recruiting address on your profiles', video: 'recruit',
          why: 'This is the best way to connect it. When a coach writes to that address, it goes straight into your app.',
          steps: ['In Recruit Inbox, tap <b>Copy</b> next to your recruiting address.', 'Open Hudl. In your recruiting profile, put that address as your contact email.', 'Do the same on NCSA and NextGoal if you still use them. If one asks for a payment or a sales call, stop and ask Mom.',
            'From now on, type that address on every college questionnaire and camp form.', 'While you\'re in Hudl, make sure it says DE / EDGE / OT and has your real height and weight.', 'Don\'t change the email you log in with. Only change the contact email.'], link: ['Open Hudl', 'https://www.hudl.com/'] },
        { id: 'gmail', day: 'today', title: 'Forward the recruiting email you already get', mom: true, video: 'recruit', why: 'Some of it comes to Mom\'s email right now, so you never see it.',
          steps: ['Look in your own email for anything from a college coach or a camp. Forward each one to your recruiting address.',
            'With Mom, open her Gmail on the computer. Click the gear, <b>See all settings</b>, then <b>Forwarding and POP/IMAP</b>.', 'Click <b>Add a forwarding address</b> and paste your recruiting address. Mom gets the code and types it in.', 'Leave <b>Disable forwarding</b> selected so her other email stays private.',
            'Click <b>Filters and Blocked Addresses</b>, then <b>Create a new filter</b>. In the From box type: <code>hudl.com OR nextgoal OR ncsasports.org</code>', 'Click <b>Create filter</b>, check <b>Forward it to</b>, pick the recruiting address, and click <b>Create filter</b> again.',
            'If your own Gmail gets coach email, do the same thing there.'] },
        { id: 'social', day: 'today', title: 'Add coach messages from social media', video: 'recruit', why: 'Those can\'t forward by themselves, so you add them. It takes a few seconds.',
          steps: ['When a coach messages you, copy it or take a screenshot.', 'In Recruit Inbox, use <b>Add a message</b>.', 'Look at <b>Needs a reply</b> every day.', 'Write your own answer and show Mom before you send it. Then tap <b>I replied</b>.'], link: ['Open my #56 app', AOS] },
        { id: 'fnd-account', day: 'tomorrow', title: 'Make your foundation account', mom: true, video: 'foundation', why: 'Right now only Mom has an account.',
          steps: ['Open the Foundation app and tap <b>Join / Volunteer</b>.', 'Fill in your name and your own email. For Role, leave it on any choice. Mom sets your real role.',
            'Check <b>This account is for someone under 18</b>. Make a password and tap <b>Create account</b>.', 'Tell Mom. She approves you as <b>Youth Founder</b>.', 'Sign in and open the <b>Launch</b> tab.'], link: ['Open Foundation app', FND] },
        { id: 'fnd-name', day: 'tomorrow', title: 'Lock in the foundation name', video: 'foundation', pay: true, why: 'Step 1 on the Launch tab is yours. Mom can\'t file until the name is picked.',
          steps: ['Meet with Carey and Charles. Carey brings name ideas. Charles checks if they\'re taken.', 'Pick one with Mom.', 'In the Launch tab, open step 1 and tap the Michigan business search. Search the exact name.',
            'Take a screenshot that shows nobody has it. Upload it in step 1.', 'Write 1 or 2 sentences about who you help and how.'], link: ['Open Foundation app', FND] },
        { id: 'fnd-board', day: 'tomorrow', title: 'List 3 to 5 adults for the board', why: 'Michigan needs at least 3 directors.',
          steps: ['Write down adults Mom trusts. At least one should not be family.', 'Put why each one is a good pick.', 'Give the list to Mom. Don\'t contact anyone yet.', 'Mom does the filings, the money and the signatures.'] }
      ] },
      Charles: { color: '#1B2951', intro: 'You\'re on the computer. Do the parts marked "with Mom" while she\'s sitting next to you.', tasks: [
        hub, school,
        { id: 'link', day: 'today', title: 'Connect the computer to Claude', mom: true, video: 'computer', why: 'Mom\'s apps can\'t reach the computer until this is done.',
          steps: ['On Mom\'s computer, open the <b>Claude</b> desktop app.', 'Ask Mom which chat to open. Open it.', 'Click <b>+</b> in the message box, then <b>Add folder</b>.', 'Pick <b>Documents</b>. Mom says yes if it asks.', 'Type <b>connected</b> and send it.'] },
        { id: 'require', day: 'today', title: 'Turn on "Require this computer"', mom: true, pay: true, video: 'computer', why: 'This lets the grades update every day again.',
          steps: ['In the Claude desktop app, click <b>Scheduled tasks</b>.', 'Click <b>Skyward → School & Chores daily update</b>.', 'Turn on <b>Require this computer</b>. Mom clicks Approve if it asks.',
            'Do the same for the task that retitles the live videos. Mom will point to it.'] },
        { id: 'awake', day: 'today', title: 'Keep the computer awake', mom: true, video: 'computer', why: 'Mom\'s jobs stop when the computer sleeps.',
          steps: ['Plug the computer in.', 'Open <b>Settings</b>, then <b>System</b>, then <b>Power & battery</b> (some computers just say Power).', 'Open the <b>sleep</b> settings. For when it\'s plugged in, set sleep to <b>Never</b>.', 'Leave Chrome and the Claude app open.'] },
        { id: 'extension', day: 'tomorrow', title: 'Reload Mom\'s Chrome extension', mom: true, video: 'computer', why: 'The new version won\'t start until it\'s reloaded.',
          steps: ['Do this after the computer is connected and Mom says the new files are in.', 'In Mom\'s crispcleaninc Chrome, type <code>chrome://extensions</code> in the address bar.', 'Find <b>Hybrid AI Cowork</b> and click the round reload arrow.', 'Stop there. Mom puts in the key and turns it on.'] },
        { id: 'momphone', day: 'tomorrow', title: 'Put Mom\'s apps on her phone', mom: true, why: 'So she can check everything in one tap.',
          steps: ['Open the Family Hub on Mom\'s phone and add it to her home screen.', 'Do the same for the Work Tracker.', 'Mom types all her own PINs.'], link: ['Open Work Tracker', 'https://crispcleaninc-dot.github.io/work-tracker/'] },
        { id: 'names', day: 'tomorrow', title: 'Check Caleb\'s foundation names', pay: true, why: 'He can\'t use a name somebody else has.',
          steps: ['Get the 5 name ideas from Carey.', 'Search each one on Google and on Michigan\'s business name search.', 'Cross off any that are taken. Give Caleb the ones that are left.'], link: ['Michigan name search', 'https://cofs.lara.state.mi.us/SearchApi/Search/Search'] },
        { id: 'voice', day: 'tomorrow', title: 'Record your lines for the debate video', mom: true, why: 'Episode 2 of Generation vs. Generation needs your real voice.',
          steps: ['Ask Mom for the script. If it isn\'t ready, read any page she picks for about 60 seconds.', 'Go to a quiet room. Turn off fans and the TV.', 'Record with your phone\'s voice recorder. Read each line twice.', 'Send the recording to Mom.'] }
      ] },
      Carey: { color: '#7a2e52', intro: 'You\'re the tester and the designer. Write down what works and what doesn\'t.', tasks: [
        hub, school,
        { id: 'names', day: 'today', title: 'Write 5 names for Caleb\'s foundation', pay: true, why: 'His foundation helps other athletes. It needs a name nobody else has.',
          steps: ['Write 5 names.', 'Next to each one, write one sentence about what it means.', 'Give the list to Charles today so he can check them.'] },
        { id: 'sites', day: 'today', title: 'Test Mom\'s business websites', mom: true, pay: true, why: 'Mom needs to know customers can reach her.',
          steps: ['Tell Mom you\'re starting. Ask her which email and phone to use for the tests.', 'Open <b>School & Chores</b> and go to <b>Want to make extra money?</b>', 'Open <b>Business website tester</b> and tap <b>Claim it</b>. All the links are there.',
            'Send one test on each page. For the name, type TEST and your first name.', 'Write down anything broken, then tap <b>I finished</b>.'], link: ['Open School & Chores', '../school/'] },
        { id: 'sign', day: 'tomorrow', title: 'Make the heating and cooling sign', pay: true, why: 'Google needs to see the name on something printed in Mom\'s video.',
          steps: ['Make a sign in big letters: <b>Crisp Cares Heating & Cooling</b>. Under it: <b>(248) 403-8982</b>.', 'Print 2 copies, or draw it neatly on poster board.', 'Give both to Mom. She records the video.'] },
        { id: 'japanese', day: 'tomorrow', title: 'Check your Japanese app', why: 'Mom is planning an upgrade and wants your ideas.',
          steps: ['Open your Japanese app from the Family Hub.', 'Do one lesson.', 'Write 3 things you want added or fixed. Give them to Mom.'], link: ['Open Family Hub', '../'] },
        { id: 'mommy', day: 'tomorrow', title: 'Test Mommy Is Human Too with Ezekiel', pay: true, why: 'Families will use this app, so it has to work.',
          steps: ['Open the app. Try <b>Coloring book</b>, <b>Make it move</b>, <b>Story makers</b> and <b>Talk with the family</b>.', 'Write down what was fun, what was confusing and what broke.', 'Don\'t buy anything or type any payment info.'], link: ['Open the app', '../mommy/'] }
      ] },
      Ezekiel: { color: '#8a4b12', intro: 'Tap Read it to me on any step and it will read it out loud.', tasks: [
        hub, school,
        { id: 'math', day: 'today', title: 'Do 3 problems in Math Coach', video: 'math', why: 'It tells you what to write on your paper, one step at a time.',
          steps: ['Get a pencil and paper.', 'Open <b>Math Homework Coach</b> and tap <b>Ezekiel</b>.', 'Type in a problem, or tap <b>Talk with me</b> and say it.', 'Write each step on your paper.', 'If you get stuck, tap <b>Hint</b> or ask it a question.', 'Do 3 problems.'], link: ['Open Math Coach', '../math-coach/'] },
        { id: 'charge', day: 'today', title: 'Charge everything and clean the computer desk', pay: true, why: 'Charles needs the desk to connect the computer.',
          steps: ['Find the phones and tablets that are low.', 'Plug each one in. Don\'t open anybody\'s messages.', 'Wipe the desk with a dry cloth. No water or spray.', 'Put the pencils, papers and cups away.'] },
        { id: 'folder', day: 'tomorrow', title: 'Empty your take-home folder', why: 'So Mom sees every paper.',
          steps: ['Take everything out of your folder.', 'Put papers for Mom on the kitchen table.', 'If you find homework, open School & Chores and tap <b>＋ Add homework</b>.'], link: ['Open School & Chores', '../school/'] },
        { id: 'mommy', day: 'tomorrow', title: 'Test Mommy Is Human Too with Carey', pay: true, why: 'You get to try the coloring book and the stories.',
          steps: ['Color one page.', 'Make a character move.', 'Make a short story.', 'Tell Carey what was fun and what didn\'t work.'], link: ['Open the app', '../mommy/'] }
      ] }
    },
    videos: { hub: ['How to use the Family Hub', 'v/hub.mp4'], school: ['How to use School & Chores', 'v/school.mp4'], recruit: ['How to connect your recruiting', 'v/recruit.mp4'],
      foundation: ['How to set up your foundation app', 'v/foundation.mp4'], computer: ['How to connect the computer', 'v/computer.mp4'], math: ['How to use Math Coach', 'v/math.mp4'] }
  };
})();
