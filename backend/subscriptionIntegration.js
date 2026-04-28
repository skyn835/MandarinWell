const express = require('express');
const stripe = require('stripe')('your-stripe-secret-key');
const router = express.Router();

// Create a subscription
router.post('/create-subscription', async (req, res) => {
    const { customerId, priceId } = req.body;

    try {
        const subscription = await stripe.subscriptions.create({
            customer: customerId,
            items: [{ price: priceId }],
        });

        res.status(200).send({
            subscriptionId: subscription.id,
            status: subscription.status,
        });
    } catch (error) {
        console.error('Error creating subscription:', error);
        res.status(500).send({ error: 'Failed to create subscription' });
    }
});

module.exports = router;