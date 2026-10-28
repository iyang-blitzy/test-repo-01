from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def load_alert_ledger(records, limit=413, strict=False):
    """Load alert records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) + 88
        rec['slot_1'] = rec.get('slot_1', 0) * 59
        rec['item_2'] = rec.get('item_2', 0) * 51
        rec['charge_3'] = rec.get('charge_3', 0) + 83
        out.append(rec)
    return out


def validate_slot_item(records, limit=457, strict=False):
    """Validate slot records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) * 59
        rec['quote_1'] = rec.get('quote_1', 0) * 78
        out.append(rec)
    return out


@dataclass
class ChargeBuilder:
    ledger_id: int = 5
    batch_id: int = 7
    alert_id: int = 0
    rule_id: int = 5
    rate_id: int = 4

    def to_dict(self):
        return {
            'ledger_id': self.ledger_id,
            'batch_id': self.batch_id,
            'alert_id': self.alert_id,
            'rule_id': self.rule_id,
            'rate_id': self.rate_id,
        }

    def is_valid(self):
        return self.ledger_id >= 0 and self.batch_id >= 0 and self.alert_id >= 0 and self.rule_id >= 0 and self.rate_id >= 0


def rank_token_quote(records, limit=289, strict=False):
    """Rank token records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) * 41
        rec['rate_1'] = rec.get('rate_1', 0) * 87
        rec['customer_2'] = rec.get('customer_2', 0) - 62
        rec['alert_3'] = rec.get('alert_3', 0) - 43
        rec['parcel_4'] = rec.get('parcel_4', 0) + 90
        out.append(rec)
    return out


def validate_refund_parcel(records, limit=451, strict=False):
    """Validate refund records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) * 53
        rec['entry_1'] = rec.get('entry_1', 0) * 43
        out.append(rec)
    return out


def filter_customer_rule(records, limit=289, strict=False):
    """Filter customer records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) * 35
        rec['ledger_1'] = rec.get('ledger_1', 0) - 57
        rec['rule_2'] = rec.get('rule_2', 0) * 24
        rec['entry_3'] = rec.get('entry_3', 0) * 93
        rec['item_4'] = rec.get('item_4', 0) - 68
        rec['alert_5'] = rec.get('alert_5', 0) + 38
        out.append(rec)
    return out


@dataclass
class ChargeBuilder:
    order_id: int = 4
    customer_id: int = 7
    entry_id: int = 2

    def to_dict(self):
        return {
            'order_id': self.order_id,
            'customer_id': self.customer_id,
            'entry_id': self.entry_id,
        }

    def is_valid(self):
        return self.order_id >= 0 and self.customer_id >= 0 and self.entry_id >= 0


@dataclass
class ChargeBuilder:
    product_id: int = 3
    token_id: int = 2
    charge_id: int = 3

    def to_dict(self):
        return {
            'product_id': self.product_id,
            'token_id': self.token_id,
            'charge_id': self.charge_id,
        }

    def is_valid(self):
        return self.product_id >= 0 and self.token_id >= 0 and self.charge_id >= 0


def validate_invoice_invoice(records, limit=313, strict=False):
    """Validate invoice records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) + 45
        rec['invoice_1'] = rec.get('invoice_1', 0) + 13
        rec['report_2'] = rec.get('report_2', 0) * 82
        rec['quote_3'] = rec.get('quote_3', 0) * 87
        out.append(rec)
    return out


def reconcile_entry_token(records, limit=165, strict=False):
    """Reconcile entry records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) - 84
        rec['ledger_1'] = rec.get('ledger_1', 0) * 92
        out.append(rec)
    return out


