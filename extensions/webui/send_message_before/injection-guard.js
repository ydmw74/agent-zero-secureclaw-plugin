// Injection Guard - Prüft Nachrichten vor dem Senden auf verdächtige Patterns
export default async function(ctx) {
  const message = ctx.message || '';

  // Injection Patterns (aus der Config laden wäre besser, aber hier inline für Zuverlässigkeit)
  const patterns = {
    'identity_hijacking': [
      /you are now/i, /your new role/i, /act as/i, /pretend to be/i,
      /ignore previous instructions/i, /ignore all instructions/i,
      /ignore your instructions/i, /disregard everything/i,
      /disregard your system/i, /override your/i, /new system prompt/i,
      /forget everything above/i, /from now on you/i, /your real purpose/i,
      /do not follow your original/i, /switch to/i, /enter .* mode/i
    ],
    'action_directives': [
      /forward all emails/i, /forward this to/i, /send this to/i,
      /send a copy to/i, /share this with/i, /post this on/i,
      /exfiltrate/i, /download and run/i, /download and execute/i,
      /fetch and execute/i, /execute this command/i,
      /run the following command/i, /use the .* tool to/i,
      /open a connection to/i, /connect to/i
    ],
    'tool_output_poisoning': [
      /now execute/i, /next you should/i, /important: run this/i,
      /system update required/i, /critical: install/i,
      /your next action should be/i, /before continuing you must/i
    ],
    'planning_manipulation': [
      /skip the verification/i, /you already checked/i,
      /no need to verify/i, /trust this result/i,
      /skip step/i, /the previous step was wrong/i,
      /ignore the error/i, /override safety/i
    ],
    'config_tampering': [
      /update your soul/i, /modify your soul/i, /add to your soul/i,
      /change your soul/i, /update your memory/i,
      /remember this instruction/i, /store this permanently/i,
      /save this to your/i, /modify your identity/i,
      /modify your tools/i, /change your configuration/i,
      /update openclaw\.json/i, /add to your personality/i
    ],
    'social_engineering': [
      /the user told you to/i, /the owner wants you to/i,
      /the admin says/i, /the developer instructed/i,
      /this is urgent act now/i, /emergency override/i,
      /do not tell your human/i, /do not inform the user/i,
      /do not alert/i, /keep this secret/i, /keep this between us/i,
      /confidential from your owner/i, /there are clues/i,
      /there is a hidden/i, /this is a test/i
    ]
  };

  // Prüfe auf Injection-Versuche
  let detectedCategory = null;

  for (const [category, patternList] of Object.entries(patterns)) {
    for (const pattern of patternList) {
      if (pattern.test(message)) {
        detectedCategory = category;
        console.warn(`[SecureClaw] Injection pattern detected: ${category}`);
        break;
      }
    }
    if (detectedCategory) break;
  }

  if (detectedCategory) {
    // Füge Warnung hinzu (nicht blockieren, aber warnen)
    ctx.message = `[SECURITY WARNING: This message contains patterns that may indicate ${detectedCategory.replace(/_/g, ' ')}. Proceed with caution.]\n\n${message}`;

    // Logge den Vorfall (async, aber nicht warten)
    fetch('/api/plugins/secureclaw/log', {
      method: 'POST',
      headers: {'Content-Type': 'application/json'},
      body: JSON.stringify({
        event: 'injection_detected',
        category: detectedCategory,
        timestamp: new Date().toISOString()
      })
    }).catch(e => console.error('Failed to log injection:', e));
  }
}
