import hashlib ,uuid
from app.utils.persona import get_persona
from app.utils.policy_loader import load_policy
from app.services.cac_service import get_current, add_value

policy = load_policy()

def deterministic_reward(txn_id):
    h = hashlib.md5(txn_id.encode()).hexdigest()
    idx = int(h, 16) % len(policy["reward_types"])
    return policy["reward_types"][idx]

def decide_reward(req):

    persona = get_persona(req.user_id)

    multiplier = policy["persona_multipliers"][persona]

    xp = min(
        req.amount * policy["xp_per_rupee"] * multiplier,
        policy["max_xp_per_txn"]
    )

    reward_type = deterministic_reward(req.txn_id)

    reward_value = 0

    reason_codes = []
    reason_codes.append("BASE_POLICY")

    if reward_type != "XP":

        cap = policy["daily_cac_cap"][persona]

        current = get_current(req.user_id,req.ts)

        # reward_percentage =policy["reward_percentage"]
        # reward_value = int(req.amount * reward_percentage)

        reward_percentage = policy["reward_values"][reward_type]
        reward_value = int(req.amount * reward_percentage)

        if current + reward_value > cap:

            reward_type = "XP"
            reward_value = 0
            reason_codes.append("CAC_LIMIT_REACHED")

        else:
            add_value(req.user_id, reward_value,req.ts)

    reason_codes.append("XP_CALCULATED")

    return {
        "decision_id": str(uuid.uuid4()),
        "policy_version": policy["policy_version"],
        "reward_type": reward_type,
        "reward_value": reward_value,
        "xp": int(xp),
        "reason_codes": reason_codes,
        "meta": {
            "persona": persona
        }
    }