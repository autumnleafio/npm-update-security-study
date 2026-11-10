const adapter = require("@ai-supply-chain-fixtures/delivery-status-adapter");
module.exports = { render: (...args) => adapter.render(...args) };
