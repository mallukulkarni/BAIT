/**
 * BAIT Cyber Safety Platform
 * Internationalization (i18n) Module
 *
 * Supported languages: 'en' (English), 'kn' (Kannada), 'hi' (Hindi)
 * Persistence: localStorage key 'bait_lang'
 */

(function () {
  const STORAGE_KEY = 'bait_lang';
  const DEFAULT_LANG = 'en';

  const translations = {
    en: {
      // Navigation
      'nav.home': 'Home',
      'nav.analyzer': 'Scam Analyzer',
      'nav.simulator': 'Scam Simulator',
      'nav.learn': 'Learn Cyber Safety',
      'nav.about': 'About',
      'nav.login': 'Login',
      'nav.getStarted': 'Get Started',
      'nav.dashboard': 'Dashboard',
      'nav.logout': 'Logout',

      // Hero
      'hero.eyebrow': 'Practical digital safety, for everyone',
      'hero.title': 'Think Before You Trust.',
      'hero.titlePrefix': 'Think before',
      'hero.titleAccent': 'you trust.',
      'hero.desc':
        'Learn to recognise suspicious messages, understand common digital scams, and make safer choices online.',
      'hero.note': 'Short lessons. Clear explanations. Practice at your own pace.',
      'hero.checkLabel': 'Before you respond',
      'hero.pause': 'Pause',
      'hero.pauseHint': 'Urgent messages can wait.',
      'hero.check': 'Check',
      'hero.checkHint': 'Use a trusted, official channel.',
      'hero.choose': 'Choose',
      'hero.chooseHint': 'Never share passwords or codes.',
      'hero.checkMessage': 'Check a suspicious message →',
      'hero.startLearning': 'Start Learning',
      'hero.analyzeBtn': 'Analyze Suspicious Content',
      'hero.simulatorBtn': 'Try Scam Simulator',

      // Common Buttons
      'btn.analyze': 'Analyze',
      'btn.submit': 'Submit',
      'btn.next': 'Next',
      'btn.back': 'Back',
      'btn.save': 'Save',
      'btn.cancel': 'Cancel',
      'btn.startLesson': 'Start Lesson',
      'btn.markComplete': 'Mark Complete',
      'btn.startSimulation': 'Start Simulation',
      'btn.submitAnswer': 'Submit Answer',
      'btn.nextScenario': 'Next Scenario',

      // Analyzer
      'analyzer.title': 'Scam Analyzer',
      'analyzer.messageTab': 'Message Analysis',
      'analyzer.urlTab': 'URL Analysis',
      'analyzer.screenshotTab': 'Screenshot Analysis',
      'analyzer.pastePlaceholder': 'Paste suspicious SMS, email, or message here...',
      'analyzer.urlPlaceholder': 'Enter URL to analyze (e.g. https://example.com)',
      'analyzer.riskLow': 'Low Risk',
      'analyzer.riskSuspicious': 'Suspicious',
      'analyzer.riskHigh': 'High Risk',
      'analyzer.indicators': 'Detected Indicators',
      'analyzer.actions': 'Recommended Actions',
      'analyzer.disclaimer': 'Disclaimer',
      'analyzer.uploadArea': 'Click to upload or drag and drop',

      // Dashboard
      'dash.welcome': 'Welcome back',
      'dash.overview': 'Overview',
      'dash.overviewDesc': 'Here is your learning overview.',
      'dash.lessonsCompleted': 'Lessons Completed',
      'dash.simulationsDone': 'Simulations Done',
      'dash.skillScore': 'Skill Score',
      'dash.skillsToImprove': 'Skills to Improve',
      'dash.recommended': 'Recommended Lessons',
      'dash.quickActions': 'Quick Actions',
      'dash.newUser': 'Welcome to BAIT! Start by taking a simulation.',

      // Skills
      'skills.phishing': 'Phishing Recognition',
      'skills.title': 'My Skills',
      'skills.urlAwareness': 'URL Awareness',
      'skills.paymentSafety': 'Payment Safety',
      'skills.socialEngineering': 'Social Engineering',
      'skills.dataProtection': 'Data Protection',

      // Auth
      'auth.email': 'Email Address',
      'auth.password': 'Password',
      'auth.confirmPassword': 'Confirm Password',
      'auth.displayName': 'Display Name',
      'auth.login': 'Sign In',
      'auth.register': 'Create Account',
      'auth.noAccount': "Don't have an account?",
      'auth.haveAccount': 'Already have an account?',

      // Settings
      'settings.title': 'Settings',
      'settings.language': 'Language',
      'settings.theme': 'Theme',
      'settings.lightMode': 'Light Mode',
      'settings.darkMode': 'Dark Mode',
      'settings.profile': 'Profile',
      'settings.saved': 'Settings saved!',
      'settings.eyebrow': 'Make BAIT work for you',
      'settings.description': 'Update your profile and learning preferences.',
      'settings.displayName': 'Display name',
      'settings.email': 'Email',
      'settings.saveProfile': 'Save profile',
      'settings.preferences': 'Preferences',
      'settings.learningLevel': 'Learning level',
      'settings.appearance': 'Appearance',
      'settings.toggleTheme': 'Toggle theme',
      'settings.savePreferences': 'Save preferences',
      'settings.profileSaved': 'Profile saved.',
      'settings.preferencesSaved': 'Preferences saved.',
      'settings.languageEnglish': 'English',
      'settings.languageKannada': 'Kannada',
      'settings.languageHindi': 'Hindi',
      'settings.levelBeginner': 'Beginner',
      'settings.levelIntermediate': 'Intermediate',
      'settings.levelAdvanced': 'Advanced',

      // Errors
      'err.required': 'This field is required',
      'err.invalidEmail': 'Please enter a valid email',
      'err.passwordMismatch': 'Passwords do not match',
      'err.network': 'Network error. Please check your connection.',
      'err.server': 'Server error. Please try again.',

      // Simulator
      'sim.title': 'Scam Simulator',
      'sim.scenario': 'Scenario',
      'sim.yourScore': 'Your Score',
      'sim.correct': 'Correct!',
      'sim.incorrect': 'Incorrect',
      'sim.warningSigns': 'Warning Signs',
      'sim.safeAction': 'Safe Action',
      'sim.completed': 'Simulation Complete!',
      'sim.finalScore': 'Final Score',

      // Learn
      'learn.title': 'Learn Cyber Safety',
      'learn.allTopics': 'All Topics',
      'learn.quiz': 'Quick Quiz',
      'learn.warningSignsTitle': 'Warning Signs',
      'learn.recommendedActions': 'Recommended Actions',
      'learn.practicalExample': 'Practical Example',
      'learn.min': 'min',
      'learn.completed': 'Completed',

      // Progress
      'progress.title': 'My Progress',
      'progress.simHistory': 'Simulation History',
      'progress.lessonHistory': 'Lesson History',
      'progress.noHistory': 'No history yet',
      'progress.eyebrow': 'Your journey so far',
      'progress.heading': 'Progress & activity',
      'progress.description': 'Review your recent practice and completed learning.',
      'progress.simPractice': 'Simulation practice',
      'progress.lessons': 'Lessons',
      'progress.simEmpty': 'Your scenario attempts will appear here.',
      'progress.lessonEmpty': 'Your lesson activity will appear here.',
      'about.eyebrow': 'About BAIT',
      'about.heading': 'Before you Act, Investigate & Think.',
      'about.description': 'BAIT is a learning platform that helps people build practical awareness of digital fraud and safer online habits.',
    },

    kn: {
      // Navigation
      'nav.home': 'ಮನೆ',
      'nav.analyzer': 'ಹಗರಣ ವಿಶ್ಲೇಷಕ',
      'nav.simulator': 'ಹಗರಣ ಸಿಮ್ಯುಲೇಟರ್',
      'nav.learn': 'ಸೈಬರ್ ಸುರಕ್ಷತೆ ಕಲಿಯಿರಿ',
      'nav.about': 'ನಮ್ಮ ಬಗ್ಗೆ',
      'nav.login': 'ಲಾಗಿನ್',
      'nav.getStarted': 'ಪ್ರಾರಂಭಿಸಿ',
      'nav.dashboard': 'ಡ್ಯಾಶ್‌ಬೋರ್ಡ್',
      'nav.logout': 'ಲಾಗ್ ಔಟ್',

      // Hero
      'hero.eyebrow': 'ಎಲ್ಲರಿಗೂ ಪ್ರಾಯೋಗಿಕ ಡಿಜಿಟಲ್ ಸುರಕ್ಷತೆ',
      'hero.title': 'ನಂಬುವ ಮೊದಲು ಯೋಚಿಸಿ.',
      'hero.titlePrefix': 'ನಂಬುವ ಮೊದಲು',
      'hero.titleAccent': 'ಯೋಚಿಸಿ.',
      'hero.desc':
        'ಅನುಮಾನಾಸ್ಪದ ಸಂದೇಶಗಳನ್ನು ಗುರುತಿಸಿ, ಸಾಮಾನ್ಯ ಡಿಜಿಟಲ್ ವಂಚನೆಗಳನ್ನು ಅರ್ಥಮಾಡಿಕೊಂಡು, ಆನ್‌ಲೈನ್‌ನಲ್ಲಿ ಹೆಚ್ಚು ಸುರಕ್ಷಿತ ಆಯ್ಕೆಗಳನ್ನು ಮಾಡಲು ಕಲಿಯಿರಿ.',
      'hero.note': 'ಚಿಕ್ಕ ಪಾಠಗಳು. ಸ್ಪಷ್ಟ ವಿವರಣೆಗಳು. ನಿಮ್ಮದೇ ವೇಗದಲ್ಲಿ ಅಭ್ಯಾಸ ಮಾಡಿ.',
      'hero.checkLabel': 'ಪ್ರತಿಕ್ರಿಯಿಸುವ ಮೊದಲು',
      'hero.pause': 'ನಿಲ್ಲಿಸಿ',
      'hero.pauseHint': 'ತುರ್ತು ಸಂದೇಶಗಳಿಗೆ ಕಾಯಬಹುದು.',
      'hero.check': 'ಪರಿಶೀಲಿಸಿ',
      'hero.checkHint': 'ನಂಬಲರ್ಹ ಅಧಿಕೃತ ಮಾರ್ಗ ಬಳಸಿ.',
      'hero.choose': 'ಆಯ್ಕೆಮಾಡಿ',
      'hero.chooseHint': 'ಪಾಸ್‌ವರ್ಡ್ ಅಥವಾ ಕೋಡ್ ಹಂಚಿಕೊಳ್ಳಬೇಡಿ.',
      'hero.checkMessage': 'ಅನುಮಾನಾಸ್ಪದ ಸಂದೇಶ ಪರಿಶೀಲಿಸಿ →',
      'hero.startLearning': 'ಕಲಿಯಲು ಪ್ರಾರಂಭಿಸಿ',
      'hero.analyzeBtn': 'ಅನುಮಾನಾಸ್ಪದ ವಿಷಯ ವಿಶ್ಲೇಷಿಸಿ',
      'hero.simulatorBtn': 'ವಂಚನೆ ಸಿಮ್ಯುಲೇಟರ್ ಪ್ರಯತ್ನಿಸಿ',

      // Common Buttons
      'btn.analyze': 'ವಿಶ್ಲೇಷಿಸಿ',
      'btn.submit': 'ಸಲ್ಲಿಸು',
      'btn.next': 'ಮುಂದೆ',
      'btn.back': 'ಹಿಂದೆ',
      'btn.save': 'ಉಳಿಸಿ',
      'btn.cancel': 'ರದ್ದು',
      'btn.startLesson': 'ಪಾಠ ಪ್ರಾರಂಭಿಸಿ',
      'btn.markComplete': 'ಪೂರ್ಣ ಮಾಡಿ',
      'btn.startSimulation': 'ಸಿಮ್ಯುಲೇಶನ್ ಪ್ರಾರಂಭಿಸಿ',
      'btn.submitAnswer': 'ಉತ್ತರ ಸಲ್ಲಿಸಿ',
      'btn.nextScenario': 'ಮುಂದಿನ ಸನ್ನಿವೇಶ',

      // Analyzer
      'analyzer.title': 'ಹಗರಣ ವಿಶ್ಲೇಷಕ',
      'analyzer.messageTab': 'ಸಂದೇಶ ವಿಶ್ಲೇಷಣೆ',
      'analyzer.urlTab': 'URL ವಿಶ್ಲೇಷಣೆ',
      'analyzer.screenshotTab': 'ಸ್ಕ್ರೀನ್‌ಶಾಟ್ ವಿಶ್ಲೇಷಣೆ',
      'analyzer.pastePlaceholder':
        'ಅನುಮಾನಾಸ್ಪದ SMS, ಇಮೇಲ್ ಅಥವಾ ಸಂದೇಶವನ್ನು ಇಲ್ಲಿ ಅಂಟಿಸಿ...',
      'analyzer.urlPlaceholder': 'ವಿಶ್ಲೇಷಿಸಲು URL ನಮೂದಿಸಿ',
      'analyzer.riskLow': 'ಕಡಿಮೆ ಅಪಾಯ',
      'analyzer.riskSuspicious': 'ಅನುಮಾನಾಸ್ಪದ',
      'analyzer.riskHigh': 'ಹೆಚ್ಚಿನ ಅಪಾಯ',
      'analyzer.indicators': 'ಪತ್ತೆಯಾದ ಸೂಚಕಗಳು',
      'analyzer.actions': 'ಶಿಫಾರಸು ಮಾಡಿದ ಕ್ರಮಗಳು',
      'analyzer.disclaimer': 'ಹಕ್ಕು ನಿರಾಕರಣೆ',
      'analyzer.uploadArea': 'ಅಪ್‌ಲೋಡ್ ಮಾಡಲು ಕ್ಲಿಕ್ ಮಾಡಿ ಅಥವಾ ಎಳೆದು ಬಿಡಿ',

      // Dashboard
      'dash.welcome': 'ಮರಳಿ ಸ್ವಾಗತ',
      'dash.overview': 'ಅವಲೋಕನ',
      'dash.overviewDesc': 'ನಿಮ್ಮ ಕಲಿಕೆಯ ಅವಲೋಕನ ಇಲ್ಲಿದೆ.',
      'dash.lessonsCompleted': 'ಪಾಠಗಳು ಪೂರ್ಣಗೊಂಡಿವೆ',
      'dash.simulationsDone': 'ಸಿಮ್ಯುಲೇಶನ್‌ಗಳು ಮುಗಿದಿವೆ',
      'dash.skillScore': 'ಕೌಶಲ್ಯ ಸ್ಕೋರ್',
      'dash.skillsToImprove': 'ಸುಧಾರಿಸಬೇಕಾದ ಕೌಶಲ್ಯಗಳು',
      'dash.recommended': 'ಶಿಫಾರಸು ಮಾಡಿದ ಪಾಠಗಳು',
      'dash.quickActions': 'ತ್ವರಿತ ಕ್ರಮಗಳು',
      'dash.newUser': 'BAIT ಗೆ ಸ್ವಾಗತ! ಸಿಮ್ಯುಲೇಶನ್ ಮೂಲಕ ಪ್ರಾರಂಭಿಸಿ.',

      // Skills
      'skills.phishing': 'ಫಿಶಿಂಗ್ ಗುರುತಿಸುವಿಕೆ',
      'skills.title': 'ನನ್ನ ಕೌಶಲ್ಯಗಳು',
      'skills.urlAwareness': 'URL ಜಾಗೃತಿ',
      'skills.paymentSafety': 'ಪಾವತಿ ಸುರಕ್ಷತೆ',
      'skills.socialEngineering': 'ಸಾಮಾಜಿಕ ಎಂಜಿನಿಯರಿಂಗ್',
      'skills.dataProtection': 'ಡೇಟಾ ಸಂರಕ್ಷಣೆ',

      // Auth
      'auth.email': 'ಇಮೇಲ್ ವಿಳಾಸ',
      'auth.password': 'ಪಾಸ್‌ವರ್ಡ್',
      'auth.confirmPassword': 'ಪಾಸ್‌ವರ್ಡ್ ದೃಢೀಕರಿಸಿ',
      'auth.displayName': 'ಪ್ರದರ್ಶನ ಹೆಸರು',
      'auth.login': 'ಸೈನ್ ಇನ್',
      'auth.register': 'ಖಾತೆ ರಚಿಸಿ',
      'auth.noAccount': 'ಖಾತೆ ಇಲ್ಲವೇ?',
      'auth.haveAccount': 'ಈಗಾಗಲೇ ಖಾತೆ ಇದೆಯೇ?',

      // Settings
      'settings.title': 'ಸೆಟ್ಟಿಂಗ್‌ಗಳು',
      'settings.language': 'ಭಾಷೆ',
      'settings.theme': 'ಥೀಮ್',
      'settings.lightMode': 'ಬೆಳಕಿನ ಮೋಡ್',
      'settings.darkMode': 'ಡಾರ್ಕ್ ಮೋಡ್',
      'settings.profile': 'ಪ್ರೊಫೈಲ್',
      'settings.saved': 'ಸೆಟ್ಟಿಂಗ್‌ಗಳು ಉಳಿಸಲಾಗಿದೆ!',
      'settings.eyebrow': 'BAIT ಅನ್ನು ನಿಮ್ಮ ಅಗತ್ಯಕ್ಕೆ ತಕ್ಕಂತೆ ಬಳಸಿ',
      'settings.description': 'ನಿಮ್ಮ ಪ್ರೊಫೈಲ್ ಮತ್ತು ಕಲಿಕೆಯ ಆದ್ಯತೆಗಳನ್ನು ನವೀಕರಿಸಿ.',
      'settings.displayName': 'ಪ್ರದರ್ಶನ ಹೆಸರು',
      'settings.email': 'ಇಮೇಲ್',
      'settings.saveProfile': 'ಪ್ರೊಫೈಲ್ ಉಳಿಸಿ',
      'settings.preferences': 'ಆದ್ಯತೆಗಳು',
      'settings.learningLevel': 'ಕಲಿಕೆಯ ಮಟ್ಟ',
      'settings.appearance': 'ಗೋಚರತೆ',
      'settings.toggleTheme': 'ಥೀಮ್ ಬದಲಾಯಿಸಿ',
      'settings.savePreferences': 'ಆದ್ಯತೆಗಳನ್ನು ಉಳಿಸಿ',
      'settings.profileSaved': 'ಪ್ರೊಫೈಲ್ ಉಳಿಸಲಾಗಿದೆ.',
      'settings.preferencesSaved': 'ಆದ್ಯತೆಗಳನ್ನು ಉಳಿಸಲಾಗಿದೆ.',
      'settings.languageEnglish': 'ಇಂಗ್ಲಿಷ್',
      'settings.languageKannada': 'ಕನ್ನಡ',
      'settings.languageHindi': 'ಹಿಂದಿ',
      'settings.levelBeginner': 'ಆರಂಭಿಕ',
      'settings.levelIntermediate': 'ಮಧ್ಯಮ',
      'settings.levelAdvanced': 'ಮುನ್ನಡೆದ',

      // Errors
      'err.required': 'ಈ ಕ್ಷೇತ್ರ ಅಗತ್ಯವಿದೆ',
      'err.invalidEmail': 'ಮಾನ್ಯ ಇಮೇಲ್ ನಮೂದಿಸಿ',
      'err.passwordMismatch': 'ಪಾಸ್‌ವರ್ಡ್‌ಗಳು ಹೊಂದಾಣಿಕೆಯಾಗುತ್ತಿಲ್ಲ',
      'err.network': 'ನೆಟ್‌ವರ್ಕ್ ದೋಷ. ನಿಮ್ಮ ಸಂಪರ್ಕ ಪರಿಶೀಲಿಸಿ.',
      'err.server': 'ಸರ್ವರ್ ದೋಷ. ದಯವಿಟ್ಟು ಮತ್ತೆ ಪ್ರಯತ್ನಿಸಿ.',

      // Simulator
      'sim.title': 'ಹಗರಣ ಸಿಮ್ಯುಲೇಟರ್',
      'sim.scenario': 'ಸನ್ನಿವೇಶ',
      'sim.yourScore': 'ನಿಮ್ಮ ಸ್ಕೋರ್',
      'sim.correct': 'ಸರಿಯಾಗಿದೆ!',
      'sim.incorrect': 'ತಪ್ಪು',
      'sim.warningSigns': 'ಎಚ್ಚರಿಕೆ ಚಿಹ್ನೆಗಳು',
      'sim.safeAction': 'ಸುರಕ್ಷಿತ ಕ್ರಮ',
      'sim.completed': 'ಸಿಮ್ಯುಲೇಶನ್ ಪೂರ್ಣಗೊಂಡಿದೆ!',
      'sim.finalScore': 'ಅಂತಿಮ ಸ್ಕೋರ್',

      // Learn
      'learn.title': 'ಸೈಬರ್ ಸುರಕ್ಷತೆ ಕಲಿಯಿರಿ',
      'learn.allTopics': 'ಎಲ್ಲಾ ವಿಷಯಗಳು',
      'learn.quiz': 'ತ್ವರಿತ ಪ್ರಶ್ನೋತ್ತರ',
      'learn.warningSignsTitle': 'ಎಚ್ಚರಿಕೆ ಚಿಹ್ನೆಗಳು',
      'learn.recommendedActions': 'ಶಿಫಾರಸು ಮಾಡಿದ ಕ್ರಮಗಳು',
      'learn.practicalExample': 'ಪ್ರಾಯೋಗಿಕ ಉದಾಹರಣೆ',
      'learn.min': 'ನಿಮಿಷ',
      'learn.completed': 'ಪೂರ್ಣಗೊಂಡಿದೆ',

      // Progress
      'progress.title': 'ನನ್ನ ಪ್ರಗತಿ',
      'progress.simHistory': 'ಸಿಮ್ಯುಲೇಶನ್ ಇತಿಹಾಸ',
      'progress.lessonHistory': 'ಪಾಠ ಇತಿಹಾಸ',
      'progress.noHistory': 'ಇನ್ನೂ ಇತಿಹಾಸವಿಲ್ಲ',
      'progress.eyebrow': 'ನಿಮ್ಮ ಪ್ರಯಾಣ ಇಲ್ಲಿಯವರೆಗೆ',
      'progress.heading': 'ಪ್ರಗತಿ ಮತ್ತು ಚಟುವಟಿಕೆ',
      'progress.description': 'ನಿಮ್ಮ ಇತ್ತೀಚಿನ ಅಭ್ಯಾಸ ಮತ್ತು ಪೂರ್ಣಗೊಂಡ ಕಲಿಕೆಯನ್ನು ಪರಿಶೀಲಿಸಿ.',
      'progress.simPractice': 'ಸಿಮ್ಯುಲೇಶನ್ ಅಭ್ಯಾಸ',
      'progress.lessons': 'ಪಾಠಗಳು',
      'progress.simEmpty': 'ನಿಮ್ಮ ಸನ್ನಿವೇಶ ಪ್ರಯತ್ನಗಳು ಇಲ್ಲಿ ಕಾಣಿಸುತ್ತವೆ.',
      'progress.lessonEmpty': 'ನಿಮ್ಮ ಪಾಠದ ಚಟುವಟಿಕೆ ಇಲ್ಲಿ ಕಾಣಿಸುತ್ತದೆ.',
      'about.eyebrow': 'BAIT ಬಗ್ಗೆ',
      'about.heading': 'ಕಾರ್ಯನಿರ್ವಹಿಸುವ ಮೊದಲು, ಪರಿಶೀಲಿಸಿ ಮತ್ತು ಯೋಚಿಸಿ.',
      'about.description': 'ಡಿಜಿಟಲ್ ವಂಚನೆಗಳ ಬಗ್ಗೆ ಪ್ರಾಯೋಗಿಕ ಅರಿವು ಮತ್ತು ಸುರಕ್ಷಿತ ಆನ್‌ಲೈನ್ ಅಭ್ಯಾಸಗಳನ್ನು ಬೆಳೆಸಲು BAIT ಸಹಾಯ ಮಾಡುತ್ತದೆ.',
    },

    hi: {
      // Navigation
      'nav.home': 'होम',
      'nav.analyzer': 'स्कैम विश्लेषक',
      'nav.simulator': 'स्कैम सिम्युलेटर',
      'nav.learn': 'साइबर सुरक्षा सीखें',
      'nav.about': 'हमारे बारे में',
      'nav.login': 'लॉगिन',
      'nav.getStarted': 'शुरू करें',
      'nav.dashboard': 'डैशबोर्ड',
      'nav.logout': 'लॉग आउट',

      // Hero
      'hero.eyebrow': 'सबके लिए व्यावहारिक डिजिटल सुरक्षा',
      'hero.title': 'भरोसा करने से पहले सोचें।',
      'hero.titlePrefix': 'भरोसा करने से',
      'hero.titleAccent': 'पहले सोचें।',
      'hero.desc':
        'संदिग्ध संदेशों को पहचानना, आम डिजिटल धोखाधड़ी को समझना और ऑनलाइन सुरक्षित विकल्प चुनना सीखें।',
      'hero.note': 'छोटे पाठ। साफ़ समझाइश। अपनी गति से अभ्यास करें।',
      'hero.checkLabel': 'जवाब देने से पहले',
      'hero.pause': 'रुकें',
      'hero.pauseHint': 'तत्काल संदेश इंतज़ार कर सकते हैं।',
      'hero.check': 'जाँचें',
      'hero.checkHint': 'आधिकारिक और भरोसेमंद माध्यम अपनाएँ।',
      'hero.choose': 'चुनें',
      'hero.chooseHint': 'पासवर्ड या कोड कभी साझा न करें।',
      'hero.checkMessage': 'संदिग्ध संदेश की जाँच करें →',
      'hero.startLearning': 'सीखना शुरू करें',
      'hero.analyzeBtn': 'संदिग्ध सामग्री विश्लेषण करें',
      'hero.simulatorBtn': 'स्कैम सिम्युलेटर आज़माएँ',

      // Common Buttons
      'btn.analyze': 'विश्लेषण करें',
      'btn.submit': 'जमा करें',
      'btn.next': 'अगला',
      'btn.back': 'वापस',
      'btn.save': 'सहेजें',
      'btn.cancel': 'रद्द करें',
      'btn.startLesson': 'पाठ शुरू करें',
      'btn.markComplete': 'पूर्ण करें',
      'btn.startSimulation': 'सिम्युलेशन शुरू करें',
      'btn.submitAnswer': 'उत्तर जमा करें',
      'btn.nextScenario': 'अगला परिदृश्य',

      // Analyzer
      'analyzer.title': 'स्कैम विश्लेषक',
      'analyzer.messageTab': 'संदेश विश्लेषण',
      'analyzer.urlTab': 'URL विश्लेषण',
      'analyzer.screenshotTab': 'स्क्रीनशॉट विश्लेषण',
      'analyzer.pastePlaceholder': 'संदिग्ध SMS, ईमेल या संदेश यहाँ पेस्ट करें...',
      'analyzer.urlPlaceholder': 'विश्लेषण के लिए URL दर्ज करें',
      'analyzer.riskLow': 'कम जोखिम',
      'analyzer.riskSuspicious': 'संदिग्ध',
      'analyzer.riskHigh': 'उच्च जोखिम',
      'analyzer.indicators': 'पता लगाए गए संकेतक',
      'analyzer.actions': 'अनुशंसित कार्रवाई',
      'analyzer.disclaimer': 'अस्वीकरण',
      'analyzer.uploadArea': 'अपलोड करने के लिए क्लिक करें या खींचें और छोड़ें',

      // Dashboard
      'dash.welcome': 'वापस स्वागत है',
      'dash.overview': 'अवलोकन',
      'dash.overviewDesc': 'यहाँ आपकी सीखने की प्रगति का अवलोकन है।',
      'dash.lessonsCompleted': 'पूर्ण पाठ',
      'dash.simulationsDone': 'सिम्युलेशन पूर्ण',
      'dash.skillScore': 'कौशल स्कोर',
      'dash.skillsToImprove': 'सुधार के लिए कौशल',
      'dash.recommended': 'अनुशंसित पाठ',
      'dash.quickActions': 'त्वरित कार्रवाई',
      'dash.newUser': 'BAIT में आपका स्वागत है! सिम्युलेशन से शुरू करें।',

      // Skills
      'skills.phishing': 'फिशिंग पहचान',
      'skills.title': 'मेरे कौशल',
      'skills.urlAwareness': 'URL जागरूकता',
      'skills.paymentSafety': 'भुगतान सुरक्षा',
      'skills.socialEngineering': 'सोशल इंजीनियरिंग',
      'skills.dataProtection': 'डेटा सुरक्षा',

      // Auth
      'auth.email': 'ईमेल पता',
      'auth.password': 'पासवर्ड',
      'auth.confirmPassword': 'पासवर्ड की पुष्टि करें',
      'auth.displayName': 'प्रदर्शन नाम',
      'auth.login': 'साइन इन',
      'auth.register': 'खाता बनाएं',
      'auth.noAccount': 'खाता नहीं है?',
      'auth.haveAccount': 'पहले से खाता है?',

      // Settings
      'settings.title': 'सेटिंग्स',
      'settings.language': 'भाषा',
      'settings.theme': 'थीम',
      'settings.lightMode': 'लाइट मोड',
      'settings.darkMode': 'डार्क मोड',
      'settings.profile': 'प्रोफ़ाइल',
      'settings.saved': 'सेटिंग्स सहेजी गईं!',
      'settings.eyebrow': 'BAIT को अपने लिए उपयोगी बनाएं',
      'settings.description': 'अपनी प्रोफ़ाइल और सीखने की प्राथमिकताएँ अपडेट करें।',
      'settings.displayName': 'प्रदर्शन नाम',
      'settings.email': 'ईमेल',
      'settings.saveProfile': 'प्रोफ़ाइल सहेजें',
      'settings.preferences': 'प्राथमिकताएँ',
      'settings.learningLevel': 'सीखने का स्तर',
      'settings.appearance': 'दिखावट',
      'settings.toggleTheme': 'थीम बदलें',
      'settings.savePreferences': 'प्राथमिकताएँ सहेजें',
      'settings.profileSaved': 'प्रोफ़ाइल सहेजी गई।',
      'settings.preferencesSaved': 'प्राथमिकताएँ सहेजी गईं।',
      'settings.languageEnglish': 'अंग्रेज़ी',
      'settings.languageKannada': 'कन्नड़',
      'settings.languageHindi': 'हिंदी',
      'settings.levelBeginner': 'शुरुआती',
      'settings.levelIntermediate': 'मध्यवर्ती',
      'settings.levelAdvanced': 'उन्नत',

      // Errors
      'err.required': 'यह फ़ील्ड आवश्यक है',
      'err.invalidEmail': 'कृपया मान्य ईमेल दर्ज करें',
      'err.passwordMismatch': 'पासवर्ड मेल नहीं खाते',
      'err.network': 'नेटवर्क त्रुटि। कृपया अपना कनेक्शन जांचें।',
      'err.server': 'सर्वर त्रुटि। कृपया पुनः प्रयास करें।',

      // Simulator
      'sim.title': 'स्कैम सिम्युलेटर',
      'sim.scenario': 'परिदृश्य',
      'sim.yourScore': 'आपका स्कोर',
      'sim.correct': 'सही!',
      'sim.incorrect': 'गलत',
      'sim.warningSigns': 'चेतावनी के संकेत',
      'sim.safeAction': 'सुरक्षित कार्रवाई',
      'sim.completed': 'सिम्युलेशन पूर्ण!',
      'sim.finalScore': 'अंतिम स्कोर',

      // Learn
      'learn.title': 'साइबर सुरक्षा सीखें',
      'learn.allTopics': 'सभी विषय',
      'learn.quiz': 'त्वरित क्विज़',
      'learn.warningSignsTitle': 'चेतावनी के संकेत',
      'learn.recommendedActions': 'अनुशंसित कार्रवाई',
      'learn.practicalExample': 'व्यावहारिक उदाहरण',
      'learn.min': 'मिनट',
      'learn.completed': 'पूर्ण',

      // Progress
      'progress.title': 'मेरी प्रगति',
      'progress.simHistory': 'सिम्युलेशन इतिहास',
      'progress.lessonHistory': 'पाठ इतिहास',
      'progress.noHistory': 'अभी तक कोई इतिहास नहीं',
      'progress.eyebrow': 'अब तक की आपकी यात्रा',
      'progress.heading': 'प्रगति और गतिविधि',
      'progress.description': 'अपने हाल के अभ्यास और पूरी की गई सीख की समीक्षा करें।',
      'progress.simPractice': 'सिम्युलेशन अभ्यास',
      'progress.lessons': 'पाठ',
      'progress.simEmpty': 'आपके परिदृश्य प्रयास यहाँ दिखाई देंगे।',
      'progress.lessonEmpty': 'आपकी पाठ गतिविधि यहाँ दिखाई देगी।',
      'about.eyebrow': 'BAIT के बारे में',
      'about.heading': 'कदम उठाने से पहले, जाँचें और सोचें।',
      'about.description': 'BAIT डिजिटल धोखाधड़ी के बारे में व्यावहारिक जागरूकता और सुरक्षित ऑनलाइन आदतें बनाने में मदद करता है।',
    },
  };

  let currentLang = DEFAULT_LANG;

  function _applyTranslations() {
    // Set textContent for data-i18n elements
    document.querySelectorAll('[data-i18n]').forEach(function (el) {
      const key = el.getAttribute('data-i18n');
      const text = window.i18n.t(key);
      if (text) el.textContent = text;
    });

    // Set placeholder attribute for data-i18n-placeholder elements
    document.querySelectorAll('[data-i18n-placeholder]').forEach(function (el) {
      const key = el.getAttribute('data-i18n-placeholder');
      const text = window.i18n.t(key);
      if (text) el.setAttribute('placeholder', text);
    });

    // Update <html lang> attribute
    document.documentElement.setAttribute('lang', currentLang);
  }

  window.i18n = {
    /**
     * Look up a translation key for the current language.
     * Falls back to English, then the key itself.
     * @param {string} key
     * @returns {string}
     */
    t: function (key) {
      const langMap = translations[currentLang];
      if (langMap && langMap[key] !== undefined) return langMap[key];
      // Fallback to English
      const enMap = translations[DEFAULT_LANG];
      if (enMap && enMap[key] !== undefined) return enMap[key];
      // Last resort: return the key
      return key;
    },

    /**
     * Switch the active language and re-translate the page.
     * @param {'en'|'kn'|'hi'} lang
     */
    setLanguage: function (lang) {
      if (!translations[lang]) {
        console.warn('[i18n] Unsupported language:', lang);
        return;
      }
      currentLang = lang;
      localStorage.setItem(STORAGE_KEY, lang);
      _applyTranslations();
    },

    /**
     * Get the currently active language code.
     * @returns {string}
     */
    getLanguage: function () {
      return currentLang;
    },

    /**
     * Initialize i18n: load persisted language preference and apply translations.
     * Call on DOMContentLoaded.
     */
    init: function () {
      const saved = localStorage.getItem(STORAGE_KEY);
      if (saved && translations[saved]) {
        currentLang = saved;
      } else {
        // Try to detect from browser language
        const browserLang = (navigator.language || '').split('-')[0].toLowerCase();
        if (translations[browserLang]) {
          currentLang = browserLang;
        } else {
          currentLang = DEFAULT_LANG;
        }
      }
      _applyTranslations();
    },
  };
})();
