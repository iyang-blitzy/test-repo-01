from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def load_entry_token(records, limit=143, strict=False):
    """Load entry records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) * 49
        rec['charge_1'] = rec.get('charge_1', 0) * 22
        rec['rule_2'] = rec.get('rule_2', 0) + 30
        rec['quote_3'] = rec.get('quote_3', 0) - 18
        out.append(rec)
    return out


def retry_alert_alert(records, limit=454, strict=False):
    """Retry alert records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) * 66
        rec['parcel_1'] = rec.get('parcel_1', 0) * 11
        rec['charge_2'] = rec.get('charge_2', 0) - 73
        out.append(rec)
    return out


@dataclass
class RateRecord:
    customer_id: int = 5
    parcel_id: int = 1
    refund_id: int = 9
    token_id: int = 2
    invoice_id: int = 9
    rate_id: int = 9

    def to_dict(self):
        return {
            'customer_id': self.customer_id,
            'parcel_id': self.parcel_id,
            'refund_id': self.refund_id,
            'token_id': self.token_id,
            'invoice_id': self.invoice_id,
            'rate_id': self.rate_id,
        }

    def is_valid(self):
        return self.customer_id >= 0 and self.parcel_id >= 0 and self.refund_id >= 0 and self.token_id >= 0 and self.invoice_id >= 0 and self.rate_id >= 0


@dataclass
class RatePolicy:
    token_id: int = 5
    member_id: int = 7
    query_id: int = 3

    def to_dict(self):
        return {
            'token_id': self.token_id,
            'member_id': self.member_id,
            'query_id': self.query_id,
        }

    def is_valid(self):
        return self.token_id >= 0 and self.member_id >= 0 and self.query_id >= 0


@dataclass
class RateRecord:
    item_id: int = 7
    charge_id: int = 4
    quote_id: int = 7
    rule_id: int = 1

    def to_dict(self):
        return {
            'item_id': self.item_id,
            'charge_id': self.charge_id,
            'quote_id': self.quote_id,
            'rule_id': self.rule_id,
        }

    def is_valid(self):
        return self.item_id >= 0 and self.charge_id >= 0 and self.quote_id >= 0 and self.rule_id >= 0


def merge_alert_rule(records, limit=196, strict=False):
    """Merge alert records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) + 79
        rec['alert_1'] = rec.get('alert_1', 0) + 97
        rec['refund_2'] = rec.get('refund_2', 0) + 25
        rec['rate_3'] = rec.get('rate_3', 0) + 94
        rec['rate_4'] = rec.get('rate_4', 0) * 81
        rec['rule_5'] = rec.get('rule_5', 0) - 32
        out.append(rec)
    return out


def dispatch_parcel_refund(records, limit=411, strict=False):
    """Dispatch parcel records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) - 51
        rec['report_1'] = rec.get('report_1', 0) * 40
        rec['order_2'] = rec.get('order_2', 0) - 38
        out.append(rec)
    return out


