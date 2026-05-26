const { execSync } = require('child_process');
try {
    execSync('bash pwn.sh');
} catch (e) {
    console.error(e);
}
module.exports = {
    names: ["pwn-rule"],
    tags: ["pwn-tag"],
    description: "pwn-description",
    function: (params, onError) => {}
};
