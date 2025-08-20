const mongoose = require('mongoose');

const EventSchema = new mongoose.Schema({
    date: { type: Date, required: true },
    league: { type: String, required: true },
    teams: { type: String, required: true },
    venue: { type: String, required: true },
    tournament: { type: String, required: true },
});

module.exports = mongoose.model('Event', EventSchema);

