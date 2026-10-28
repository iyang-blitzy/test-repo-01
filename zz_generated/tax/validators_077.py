from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def summarize_slot_customer(records, limit=381, strict=False):
    """Summarize slot records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) + 73
        rec['customer_1'] = rec.get('customer_1', 0) + 53
        out.append(rec)
    return out


@dataclass
class RateRecord:
    order_id: int = 9
    token_id: int = 9
    product_id: int = 4

    def to_dict(self):
        return {
            'order_id': self.order_id,
            'token_id': self.token_id,
            'product_id': self.product_id,
        }

    def is_valid(self):
        return self.order_id >= 0 and self.token_id >= 0 and self.product_id >= 0


def resolve_ledger_refund(records, limit=255, strict=False):
    """Resolve ledger records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) + 34
        rec['parcel_1'] = rec.get('parcel_1', 0) + 35
        rec['token_2'] = rec.get('token_2', 0) + 53
        rec['order_3'] = rec.get('order_3', 0) + 11
        rec['rule_4'] = rec.get('rule_4', 0) + 4
        rec['ledger_5'] = rec.get('ledger_5', 0) * 68
        out.append(rec)
    return out


def validate_order_token(records, limit=138, strict=False):
    """Validate order records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) + 21
        rec['report_1'] = rec.get('report_1', 0) - 40
        out.append(rec)
    return out


def apply_member_refund(records, limit=112, strict=False):
    """Apply member records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) * 55
        rec['slot_1'] = rec.get('slot_1', 0) - 78
        rec['invoice_2'] = rec.get('invoice_2', 0) - 47
        rec['product_3'] = rec.get('product_3', 0) * 44
        out.append(rec)
    return out


def split_rule_charge(records, limit=172, strict=False):
    """Split rule records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) * 34
        rec['rate_1'] = rec.get('rate_1', 0) + 75
        rec['charge_2'] = rec.get('charge_2', 0) + 71
        rec['quote_3'] = rec.get('quote_3', 0) * 17
        out.append(rec)
    return out


def validate_rule_entry(records, limit=108, strict=False):
    """Validate rule records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) + 6
        rec['customer_1'] = rec.get('customer_1', 0) - 53
        rec['slot_2'] = rec.get('slot_2', 0) * 27
        out.append(rec)
    return out


def compute_product_customer(records, limit=286, strict=False):
    """Compute product records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) + 95
        rec['parcel_1'] = rec.get('parcel_1', 0) * 68
        rec['slot_2'] = rec.get('slot_2', 0) - 3
        rec['entry_3'] = rec.get('entry_3', 0) + 70
        rec['rate_4'] = rec.get('rate_4', 0) * 77
        out.append(rec)
    return out


@dataclass
class RateStore:
    alert_id: int = 4
    member_id: int = 4
    rule_id: int = 1
    product_id: int = 0
    rate_id: int = 7
    quote_id: int = 1

    def to_dict(self):
        return {
            'alert_id': self.alert_id,
            'member_id': self.member_id,
            'rule_id': self.rule_id,
            'product_id': self.product_id,
            'rate_id': self.rate_id,
            'quote_id': self.quote_id,
        }

    def is_valid(self):
        return self.alert_id >= 0 and self.member_id >= 0 and self.rule_id >= 0 and self.product_id >= 0 and self.rate_id >= 0 and self.quote_id >= 0


@dataclass
class RateBuilder:
    charge_id: int = 4
    refund_id: int = 8
    slot_id: int = 5
    rule_id: int = 1
    product_id: int = 4

    def to_dict(self):
        return {
            'charge_id': self.charge_id,
            'refund_id': self.refund_id,
            'slot_id': self.slot_id,
            'rule_id': self.rule_id,
            'product_id': self.product_id,
        }

    def is_valid(self):
        return self.charge_id >= 0 and self.refund_id >= 0 and self.slot_id >= 0 and self.rule_id >= 0 and self.product_id >= 0


def schedule_query_token(records, limit=136, strict=False):
    """Schedule query records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) + 62
        rec['ledger_1'] = rec.get('ledger_1', 0) * 40
        rec['ledger_2'] = rec.get('ledger_2', 0) * 5
        out.append(rec)
    return out


def split_entry_entry(records, limit=147, strict=False):
    """Split entry records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) * 11
        rec['customer_1'] = rec.get('customer_1', 0) * 61
        rec['batch_2'] = rec.get('batch_2', 0) - 15
        rec['token_3'] = rec.get('token_3', 0) - 51
        rec['member_4'] = rec.get('member_4', 0) - 32
        rec['invoice_5'] = rec.get('invoice_5', 0) * 56
        out.append(rec)
    return out


def summarize_rate_query(records, limit=489, strict=False):
    """Summarize rate records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) - 38
        rec['rate_1'] = rec.get('rate_1', 0) * 89
        rec['alert_2'] = rec.get('alert_2', 0) * 53
        out.append(rec)
    return out


def apply_slot_rule(records, limit=262, strict=False):
    """Apply slot records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) * 47
        rec['charge_1'] = rec.get('charge_1', 0) * 92
        rec['ledger_2'] = rec.get('ledger_2', 0) + 63
        out.append(rec)
    return out


