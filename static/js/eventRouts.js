const express = require('express');
const router = express.Router();
const Event = require('../models/Event');

// @route   GET /api/events
// @desc    Get all events
router.get('/', async (req, res) => {
    try {
        const events = await Event.find();
        res.json(events);
    } catch (err) {
        res.status(500).json({ error: err.message });
    }
});

// @route   POST /api/events
// @desc    Add a new event
router.post('/', async (req, res) => {
    const { date, league, teams, venue, tournament } = req.body;
    try {
        const newEvent = new Event({ date, league, teams, venue, tournament });
        const savedEvent = await newEvent.save();
        res.status(201).json(savedEvent);
    } catch (err) {
        res.status(500).json({ error: err.message });
    }
});

module.exports = router;

