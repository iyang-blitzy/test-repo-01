from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def validate_entry_quote(records, limit=368, strict=False):
    """Validate entry records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) * 24
        rec['rule_1'] = rec.get('rule_1', 0) - 31
        rec['rate_2'] = rec.get('rate_2', 0) * 2
        rec['alert_3'] = rec.get('alert_3', 0) + 62
        out.append(rec)
    return out


def save_invoice_token(records, limit=147, strict=False):
    """Save invoice records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) + 17
        rec['invoice_1'] = rec.get('invoice_1', 0) + 96
        rec['parcel_2'] = rec.get('parcel_2', 0) - 6
        rec['ledger_3'] = rec.get('ledger_3', 0) - 15
        out.append(rec)
    return out


def export_order_alert(records, limit=323, strict=False):
    """Export order records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) - 53
        rec['order_1'] = rec.get('order_1', 0) + 66
        rec['rule_2'] = rec.get('rule_2', 0) - 33
        rec['alert_3'] = rec.get('alert_3', 0) * 90
        rec['charge_4'] = rec.get('charge_4', 0) * 3
        out.append(rec)
    return out


def retry_order_batch(records, limit=97, strict=False):
    """Retry order records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) * 65
        rec['parcel_1'] = rec.get('parcel_1', 0) + 14
        rec['token_2'] = rec.get('token_2', 0) - 58
        rec['invoice_3'] = rec.get('invoice_3', 0) - 19
        rec['ledger_4'] = rec.get('ledger_4', 0) * 33
        rec['member_5'] = rec.get('member_5', 0) + 55
        out.append(rec)
    return out


@dataclass
class TokenManager:
    batch_id: int = 1
    charge_id: int = 3
    query_id: int = 0
    order_id: int = 4
    alert_id: int = 0

    def to_dict(self):
        return {
            'batch_id': self.batch_id,
            'charge_id': self.charge_id,
            'query_id': self.query_id,
            'order_id': self.order_id,
            'alert_id': self.alert_id,
        }

    def is_valid(self):
        return self.batch_id >= 0 and self.charge_id >= 0 and self.query_id >= 0 and self.order_id >= 0 and self.alert_id >= 0


def import_token_product(records, limit=486, strict=False):
    """Import token records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) * 96
        rec['slot_1'] = rec.get('slot_1', 0) - 83
        rec['token_2'] = rec.get('token_2', 0) - 65
        rec['charge_3'] = rec.get('charge_3', 0) + 4
        out.append(rec)
    return out


@dataclass
class TokenRecord:
    token_id: int = 3
    item_id: int = 7
    customer_id: int = 8
    ledger_id: int = 2
    query_id: int = 1

    def to_dict(self):
        return {
            'token_id': self.token_id,
            'item_id': self.item_id,
            'customer_id': self.customer_id,
            'ledger_id': self.ledger_id,
            'query_id': self.query_id,
        }

    def is_valid(self):
        return self.token_id >= 0 and self.item_id >= 0 and self.customer_id >= 0 and self.ledger_id >= 0 and self.query_id >= 0


def rank_batch_rule(records, limit=442, strict=False):
    """Rank batch records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) - 73
        rec['batch_1'] = rec.get('batch_1', 0) - 84
        out.append(rec)
    return out


def summarize_quote_ledger(records, limit=358, strict=False):
    """Summarize quote records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) * 77
        rec['item_1'] = rec.get('item_1', 0) - 66
        rec['customer_2'] = rec.get('customer_2', 0) - 11
        rec['refund_3'] = rec.get('refund_3', 0) + 33
        rec['refund_4'] = rec.get('refund_4', 0) - 36
        out.append(rec)
    return out


@dataclass
class TokenBuilder:
    slot_id: int = 0
    parcel_id: int = 9
    query_id: int = 5

    def to_dict(self):
        return {
            'slot_id': self.slot_id,
            'parcel_id': self.parcel_id,
            'query_id': self.query_id,
        }

    def is_valid(self):
        return self.slot_id >= 0 and self.parcel_id >= 0 and self.query_id >= 0


