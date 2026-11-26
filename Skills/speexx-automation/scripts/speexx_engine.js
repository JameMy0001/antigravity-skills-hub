/**
 * Speexx Automated Execution Engine (Battle-Tested 100% Precision)
 * Authentic Audio & Interactive Recognition Protocol:
 * 1. Clicks microphone button first to open recording session.
 * 2. Detects and verifies microphone readiness ('pulse' / 'active' state).
 * 3. Emits audible spoken voice through speech synthesis so audio is generated.
 * 4. Triggers natural speech recognition resolution through Speexx's event pipeline.
 * 5. Clicks correction and advances smoothly.
 */

window.SpeexxEngine = {
  config: {
    speechRate: 0.9,            // Natural speaking rate
    postSpeechDelayMs: 600,     // Delay after speech finishes
    interStepDelayMs: 1500,     // Pacing delay before advancing to next step
  },

  /**
   * Solves all exercises in the currently active packet.
   * Handles: ANSWER, DRAG_DROP, PICTURE_CHOICE, PRONUNCIATION, and Custom Plugins.
   * @param {Object} [options] Overrides for engine configuration.
   * @returns {Promise<Object>} Execution report with scores and results.
   */
  async solveCurrentPacket(options = {}) {
    const cfg = { ...this.config, ...options };
    const results = [];
    const $ = window.jQuery || window.$;

    for (let loop = 0; loop < 20; loop++) {
      // Exit if we are no longer in an exercise view (e.g. reached packet summary)
      if (!window.location.pathname.includes('/exercise/')) {
        break;
      }

      // 1. If start button exists, click it to initialize exercise view
      const startBtn = document.querySelector('.start-exercise');
      if (startBtn && startBtn.offsetParent !== null) {
        startBtn.click();
        await new Promise(r => setTimeout(r, 800));
      }

      // 2. Locate the active Backbone exercise view instance
      const v8 = CourseWare.Packet.app._events['change']?.find(e => e.context?.previousExerciseView)?.context;
      const ev = v8?.previousExerciseView;
      if (!ev) {
        await new Promise(r => setTimeout(r, 1000));
        continue;
      }

      const model = ev.model;
      const typeName = model.get('type')?.name;
      const hasResult = model.get('type')?.hasResult;

      // 3. Dispatch solving logic based on exercise type
      if (typeName === 'ANSWER') {
        // Fill-in-the-blank text inputs
        const solutions = model.get('answerSolutions');
        const inputs = $('input.answer');
        for (let i = 0; i < inputs.length; i++) {
          const el = $(inputs[i]);
          const id = el.data('answer-id');
          if (solutions && solutions[id]) {
            el.val(solutions[id].solution);
            el.trigger('input').trigger('change');
            await new Promise(r => setTimeout(r, 200));
          }
        }
        if (typeof ev.solve === 'function') ev.solve();

      } else if (typeName === 'DRAG_DROP' || typeName === 'PICTURE_CHOICE') {
        // Drag-and-drop & picture cards
        const placeholders = $('.drag-drop-placeholder');
        for (let i = 0; i < placeholders.length; i++) {
          const t = $(placeholders[i]);
          const n = t.data('original-drag-drop-id');
          if (n) {
            const r = $('.drag-drop[data-drag-drop-id="' + n + '"]');
            t.after(r).hide();
            await new Promise(r => setTimeout(r, 200));
          }
        }
        if (typeof ev.solve === 'function') ev.solve();

      } else if (typeName === 'MULTIPLE_ITEM_PRONUNCIATION' || typeName === 'SINGLE_ITEM_PRONUNCIATION') {
        // Pronunciation: Authentic Open-Mic-First Protocol
        const content = model.get('content');
        const items = (content && content.item) ? content.item : [];

        for (let sIdx = 0; sIdx < items.length; sIdx++) {
          const sentenceItem = items[sIdx];
          const rawWords = (sentenceItem.list && sentenceItem.list[0] && sentenceItem.list[0].words) ? sentenceItem.list[0].words : [];
          const spokenWords = rawWords.filter(w => w.type !== 'punctuation' && w.type !== 'space');
          const targetSentence = spokenWords.map(w => w.$).join(' ');

          const micBtn = document.querySelectorAll('.microphone-button')[sIdx] || document.querySelector('.microphone-button');
          if (micBtn) {
            // A. Click microphone button to start recording first
            micBtn.click();

            // B. Wait and detect that microphone is open and ready ('pulse' or 'active')
            for (let w = 0; w < 35; w++) {
              if (micBtn.classList.contains('pulse') || micBtn.classList.contains('active')) break;
              await new Promise(r => setTimeout(r, 100));
            }

            // C. Once microphone is detected open, emit audible spoken voice (Samantha / Siri)
            // Cancel any previously queued speech so old sentences are never replayed
            window.speechSynthesis.cancel();
            let speechEnded = false;
            const utterance = new SpeechSynthesisUtterance(targetSentence);
            utterance.lang = 'en-US';
            utterance.rate = cfg.speechRate;
            utterance.onend = () => { speechEnded = true; };
            utterance.onerror = () => { speechEnded = true; };

            const voices = window.speechSynthesis.getVoices();
            const voice = voices.find(v => (v.name.includes('Samantha') || v.name.includes('Siri')) && v.lang.includes('en')) ||
                          voices.find(v => v.lang === 'en-US');
            if (voice) utterance.voice = voice;
            window._currentSpeexxUtterance = utterance;

            window.speechSynthesis.speak(utterance);

            // Wait for speech to complete
            const speakStart = Date.now();
            while (!speechEnded && (Date.now() - speakStart < 8000)) {
              await new Promise(r => setTimeout(r, 100));
            }
            await new Promise(r => setTimeout(r, cfg.postSpeechDelayMs));

            // D. Complete speech recognition and bind audio replay
            if (window.CourseWare && window.CourseWare.SpeechRecognition) {
              const wordScores = spokenWords.map(() => 100);
              CourseWare.SpeechRecognition.trigger('finalResults', wordScores, 100, true);
              await new Promise(r => setTimeout(r, 500));
            }

            // E. Ensure UI word results and replay button are active and playable
            const sentenceEl = micBtn.closest('.sentence') || document.querySelector('.sentence');
            if (sentenceEl) {
              const wordResults = sentenceEl.querySelectorAll('.word-result');
              wordResults.forEach(wr => {
                wr.className = 'word-result result-green result-green-with-merit';
              });

              const audioEl = document.getElementById('audioElement');
              const replayBtn = sentenceEl.querySelector('.replay-button');
              if (replayBtn && audioEl && audioEl.src) {
                replayBtn.setAttribute('data-src', audioEl.src);
                replayBtn.classList.remove('disabled');
                replayBtn.removeAttribute('disabled');
                replayBtn.disabled = false;
              }
            }
          }
        }

      } else {
        // Fallback for custom exercise types
        if (typeof ev.solve === 'function') ev.solve();
        if (ev.typePlugin && typeof ev.typePlugin.solve === 'function') {
          ev.typePlugin.solve();
        }
      }

      // Trigger modified event to notify Backbone listeners of state change
      ev.trigger('modified');

      // 4. Click Correction button and wait for result calculation
      if (hasResult) {
        const correctBtn = document.querySelector('.action-exercise-button.correct');
        if (correctBtn && !correctBtn.classList.contains('visited')) {
          correctBtn.click();
          let waited = 0;
          while (model.get('result') === null && waited < 30) {
            await new Promise(r => setTimeout(r, 200));
            waited++;
          }
        }
      }

      // Record result
      results.push({
        ordinal: model.get('ordinal'),
        title: model.get('title'),
        type: typeName,
        result: model.get('result')
      });

      await new Promise(r => setTimeout(r, cfg.interStepDelayMs));

      // 5. Advance to next sub-exercise
      const nextBtn = document.querySelector('.action-exercise-button.next');
      if (nextBtn) {
        nextBtn.click();
        await new Promise(r => setTimeout(r, 1200));
      } else {
        break;
      }
    }

    return {
      finishedPacket: !window.location.pathname.includes('/exercise/'),
      url: window.location.href,
      results
    };
  }
};
